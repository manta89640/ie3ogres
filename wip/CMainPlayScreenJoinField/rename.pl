BEGIN { open F, $ENV{REN}; while (<F>) { chomp; my ($a, $b) = split; push @r, [$a, $b]; } }
for $p (@r) { my ($a, $b) = @$p; s/\b\Q$a\E\b/$b/g; }
