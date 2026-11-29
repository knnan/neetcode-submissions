class Solution:
    def simplifyPath(self, path: str) -> str:

        """



        """

        st = []

        period_cnt = 0

        def simplify_prev_for_slash():
            nonlocal period_cnt
            if not st:
                st.append("/")
                return
            
            prev = st[-1]

            if prev == "/":
                return
            
            if prev == ".":
                if period_cnt > 2:
                    st.append("/")
                    period_cnt = 0
                elif period_cnt == 1:
                    st.pop()
                    period_cnt = 0
                else:
                    st.pop()
                    st.pop()
                    slash_count = 0

                    while len(st) > 1 and slash_count < 2:
                        
                        if st[-1] == "/" :
                            slash_count += 1
                            if slash_count <= 1:
                                
                                st.pop()
                        else:
                            st.pop()
                    
                    period_cnt = 0
            else:
                st.append(ch)




        for ch in path+"/":
            if ch == ".":
                st.append(ch)
                period_cnt += 1
            elif ch == "/":
                print(st)
                simplify_prev_for_slash()

                
            else:
                st.append(ch)
        if len(st) > 1 and st[-1] == "/":
            st.pop()
        
        return "".join(st)
    
        