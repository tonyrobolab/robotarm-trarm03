# --------------------------------------------------------------------------------
#   File        interp.py
#
#   Version     v0.1  2025.11.14  Tony Kwon
#                   Initial revision
# --------------------------------------------------------------------------------

# --------------------------------------------------------------------------------
#   Import
# --------------------------------------------------------------------------------
import copy


# --------------------------------------------------------------------------------
#   Class - Interp
# --------------------------------------------------------------------------------
class Interp:
    def get_interp_lists(self, arrs, step):
        arr_list = []
        arr_list.append(arrs[0])
        for i in range(len(arrs) - 1):
            arr_list.extend(self.get_interp_list(arrs[i], arrs[i + 1], step))
            # arr_list.append(arrs[i + 1])
        return arr_list

    def get_interp_list(self, arr1, arr2, step):
        if arr1 == arr2:
            return []

        arr_list = []
        arr_curr = copy.copy(arr1)
        arr_target = copy.copy(arr2)
        cnt = int(self.get_max_value(arr_curr, arr_target) / step)
        for _ in range(cnt):
            arr = []
            for i in range(len(arr_curr)):
                if arr_curr[i] < arr_target[i]:
                    if arr_curr[i] < (arr_target[i] + step):
                        arr.append(arr_curr[i] + step)
                    else:
                        arr.append(arr_target[i])
                else:
                    if (arr_curr[i] - step) > arr_target[i]:
                        arr.append(arr_curr[i] - step)
                    else:
                        arr.append(arr_target[i])
                arr_curr[i] = arr[i]
            arr_list.append(arr)

        # Add last list
        if all(x == y for x, y in zip(arr2, arr_list[-1])) is False:
            arr_list.append(arr_target)

        return arr_list

    def get_max_value(self, arr1, arr2):
        diffs = [abs(x - y) for x, y in zip(arr1, arr2)]
        return max(diffs)
