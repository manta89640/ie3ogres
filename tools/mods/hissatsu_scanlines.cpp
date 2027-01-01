#include "ndscore.cpp"
#include <cmath>

static int spanWidth(const Polygon &polygon, int y)
{
    double left = 256, right = 0;
    auto previous = polygon.Vertices[polygon.NumVertices - 1]->FinalPosition;
    for (unsigned i = 0; i < polygon.NumVertices; ++i) {
        auto point = polygon.Vertices[i]->FinalPosition;
        if ((point[1] > y) != (previous[1] > y)) {
            double x = previous[0] + (point[0] - previous[0]) * (y + 0.5 - previous[1]) / (point[1] - previous[1]);
            left = std::min(left, x);
            right = std::max(right, x);
        }
        previous = point;
    }
    return std::max(1, int(std::round(right - left)));
}

extern "C" int peakScanlineDebt()
{
    const auto &gpu = nds->GPU.GPU3D;
    int cycles[192] = {};
    for (unsigned i = 0; i < gpu.RenderNumPolygons; ++i) {
        const Polygon &polygon = *gpu.RenderPolygonRAM[i];
        if (polygon.Degenerate) continue;
        for (int y = std::max(0, polygon.YTop); y < std::min(192, polygon.YBottom); ++y) {
            cycles[y] += 8 + spanWidth(polygon, y);
        }
    }

    int debt = 0, peak = 0;
    for (int cost : cycles) {
        debt = std::max(0, debt + cost - 2126);
        peak = std::max(peak, debt);
    }
    return peak;
}
