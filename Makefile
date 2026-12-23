CXX      := g++
CXXFLAGS := -std=c++17 -O2 -Wall -Wextra -Wpedantic
SANFLAGS := -std=c++17 -O1 -g -Wall -Wextra -Wpedantic -fsanitize=address,undefined

TARGET   := build/live_survey
TEST_BIN := build/test_simple
HEADERS  := src/partA_median.h src/partB_mode.h src/partC_rank.h src/partD_range.h

.PHONY: all run test sanitize clean

all: $(TARGET)

build:
	mkdir -p build

$(TARGET): src/main.cpp $(HEADERS) | build
	$(CXX) $(CXXFLAGS) src/main.cpp -o $(TARGET)

$(TEST_BIN): tests/test_simple.cpp $(HEADERS) | build
	$(CXX) $(CXXFLAGS) tests/test_simple.cpp -o $(TEST_BIN)

run: $(TARGET)
	./$(TARGET)

test: $(TEST_BIN)
	./$(TEST_BIN)

sanitize: build
	$(CXX) $(SANFLAGS) tests/test_simple.cpp -o build/test_simple_san
	./build/test_simple_san

clean:
	rm -rf build
