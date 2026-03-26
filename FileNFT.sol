// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

import "https://github.com/OpenZeppelin/openzeppelin-contracts/blob/master/contracts/token/ERC721/ERC721.sol";

contract FileNFT is ERC721 {

    uint public tokenCount;

    struct FileData {
        string fileHash;
        uint timestamp;
    }

    mapping(uint => FileData) public files;

    constructor() ERC721("FileNFT", "FNFT") {}

    function uploadFile(string memory _hash) public {
        tokenCount++;

        _safeMint(msg.sender, tokenCount);

        files[tokenCount] = FileData(_hash, block.timestamp);
    }

    function getFile(uint tokenId) public view returns (string memory, uint) {
        return (files[tokenId].fileHash, files[tokenId].timestamp);
    }
}