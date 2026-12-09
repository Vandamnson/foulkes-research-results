// Generate the only new on-disk coefficient layers required at (10,16).
#include "engine.hpp"

int main(int argc, char** argv) {
    try {
        require(argc == 4, "usage: precursors DIRECTORY WORKERS OUTER_LIMIT");
        fs::path directory = argv[1];
        int workers = std::stoi(argv[2]), limit = std::stoi(argv[3]);
        require(workers >= 1 && workers <= 16 && limit >= 0 && limit <= 9,
                "invalid worker count or outer limit");
        fs::create_directories(directory);
        JobLock lock(directory);
        Partitions index;
        run(directory, index, 16, limit, workers);
    } catch (const std::exception& e) {
        std::cerr << e.what() << '\n';
        return 1;
    }
}
