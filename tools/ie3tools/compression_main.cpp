#include "compression.hpp"

#include <cstdlib>
#include <cstring>

int main(int argc, char **argv)
{
    if (strcmp("-h", argv[1]) == 0) {
show_help:
        fprintf(stderr, "usage: compression [-h] (-d | -c) input output\n");
        fprintf(stderr, "\nLZ compression methods.\n");
        fprintf(stderr, "\noptions:\n");
        fprintf(stderr, "\tinput\tInput path\n");
        fprintf(stderr, "\toutput\tOutput path\n");
        fprintf(stderr, "\t-h\tshow this help message and exit\n");
        fprintf(stderr, "\t-d\tUncompress.\n");
        fprintf(stderr, "\t-c\tCompress.\n");

        return 0;
    } else if (strcmp("-d", argv[1]) == 0) {
        FILE *file = fopen(argv[2], "rb");
        if (file == NULL) {
            fprintf(stderr, "compression: could not open %s\n", argv[2]);
            exit(-1);
        }
        fseek(file, 0, SEEK_END);
        size_t size = ftell(file);
        fseek(file, 0, SEEK_SET);

        void *data = malloc(size);
        if (!data) {
            exit(-1);
        }
        fread(data, size, 1, file);
        fclose(file);

        size_t uncompSize = GetUncompressedSize(data);
        void *uncompData = malloc(uncompSize);
        if (!uncompData) {
            exit(-1);
        }
        if (!Uncompress(uncompData, data)) {
            fprintf(stderr, "compression: uncompression failed %s\n", argv[2]);
            exit(-1);
        }
        free(data);

        FILE *out = fopen(argv[3], "wb");
        if (out == NULL) {
            fprintf(stderr, "compression: could not open %s\n", argv[3]);
            exit(-1);
        }
        fwrite(uncompData, uncompSize, 1, out);
        fclose(out);

        free(uncompData);

        return 0;
    } else if (strcmp("-c", argv[1]) == 0) {
        FILE *file = fopen(argv[2], "rb");
        if (file == NULL) {
            fprintf(stderr, "compression: could not open %s\n", argv[4]);
            exit(-1);
        }
        fseek(file, 0, SEEK_END);
        size_t size = ftell(file);
        fseek(file, 0, SEEK_SET);

        void *data = malloc(size);
        if (!data) {
            exit(-1);
        }
        fread(data, size, 1, file);
        fclose(file);

        size_t compSize;
        void *compData = Compress(data, size, COMPRESSION_LZ, &compSize);

        FILE *out = fopen(argv[3], "wb");
        if (out == NULL) {
            fprintf(stderr, "compression: could not open %s\n", argv[3]);
            exit(-1);
        }
        fwrite(compData, compSize, 1, out);
        fclose(out);

        free(compData);

        return 0;
    } else {
        goto show_help;
    }
}
