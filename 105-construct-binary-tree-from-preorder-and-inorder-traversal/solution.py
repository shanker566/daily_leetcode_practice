class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        inorder_idx = {val: i for i, val in enumerate(inorder)}

        def build(pre_start: int, in_start: int, size: int) -> Optional[TreeNode]:
            if size <= 0:
                return None

            root_val = preorder[pre_start]
            root_idx = inorder_idx[root_val]
            left_size = root_idx - in_start

            left = build(pre_start + 1, in_start, left_size)
            right = build(pre_start + 1 + left_size, root_idx + 1, size - 1 - left_size)
            return TreeNode(root_val, left, right)

        return build(0, 0, len(preorder))
