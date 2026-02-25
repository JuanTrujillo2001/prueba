#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import array

def main():

    linked_list = [] 

    while True:
        print("\n" + "="*50)
        print("        MENÚ DE OPCIONES")
        print("="*50)
        print("1. Opción 1: Insert head")
        print("2. Opción 2: Insert tail")
        print("3. Opción 3: Remove an element")
        print("4. Opción 4: Remove all duplicate nodes")
        print("5. Opción 5: Search for an element")
        print("6. Opción 6: Size of the list")
        print("7. Opción 7: Salir del programa")
        print("="*50)
        
        try:
            opcion = int(input("Seleccione una opción (1-7): "))
            
            if opcion == 1:
                print("\n--- Insert Head ---")
                data = input("Ingrese el dato a insertar al inicio: ")
                new_node = {'data': data, 'next': None}
                if linked_list:
                    new_node['next'] = linked_list[0]
                    new_node['prev'] = None
                    linked_list[0]['prev'] = new_node
                linked_list.insert(0, new_node)
                print(f"Dato '{data}' insertado al inicio.")
                
            elif opcion == 2:
                print("\n--- Insert Tail ---")
                data = input("Ingrese el dato a insertar al final: ")
                new_node = {'data': data, 'next': None}
                if linked_list:
                    linked_list[-1]['next'] = new_node
                    new_node['prev'] = linked_list[-1]
                linked_list.append(new_node)
                print(f"Dato '{data}' insertado al final.")
                
            elif opcion == 3:   
                print("\n--- Remove an element ---")
                data = input("Ingrese el dato a eliminar: ")
                removed = False
                for i, node in enumerate(linked_list):
                    if node['data'] == data:
                        # Reconectar nodos anteriores y siguientes
                        prev_node = node.get('prev')
                        next_node = node.get('next')
                        
                        if prev_node is not None:
                            prev_node['next'] = next_node
                        if next_node is not None:
                            next_node['prev'] = prev_node
                            
                        linked_list.pop(i)
                        print(f"Dato '{data}' eliminado del nodo {i}")
                        removed = True
                        break
                        
                if not removed:
                    print(f"Dato '{data}' no encontrado en la lista.")
                
            elif opcion == 4:
                print("\n--- Remove all duplicate nodes ---")
                seen_data = set()
                nodes_to_remove = []
                
                # Primero identificar duplicados
                for i, node in enumerate(linked_list):
                    if node['data'] in seen_data:
                        nodes_to_remove.append(i)
                    else:
                        seen_data.add(node['data'])
                
                # Eliminar duplicados en orden inverso para no afectar índices
                for i in reversed(nodes_to_remove):
                    node = linked_list[i]
                    prev_node = node.get('prev')
                    next_node = node.get('next')
                    
                    # Reconectar nodos
                    if prev_node is not None:
                        prev_node['next'] = next_node
                    if next_node is not None:
                        next_node['prev'] = prev_node
                    
                    # Eliminar nodo
                    linked_list.pop(i)
                    print(f"Dato '{node['data']}' eliminado duplicado.")
                
                if not nodes_to_remove:
                    print("No se encontraron duplicados.")
                
            elif opcion == 5:
                print("\n--- Search for an element ---")
                data = input("Ingrese el dato a buscar: ")
                found = False
                for i, node in enumerate(linked_list):
                    if node['data'] == data:
                        print(f"Dato '{data}' encontrado en el nodo {i}")
                        found = True
                        break
                if not found:
                    print(f"Dato '{data}' no encontrado en la lista.")
                
            elif opcion == 6:
                print(f"\n--- Size of the List ---")
                print(f"Tamaño actual de la lista: {len(linked_list)} elementos")
                if linked_list:
                    print("Elementos en la lista:")
                    for i, node in enumerate(linked_list):
                        next_data = node['next']['data'] if node['next'] else None
                        print(f"  Nodo {i}: {node['data']} -> {next_data}")
                
            elif opcion == 7:
                print("\n¡Gracias por usar el programa! ¡Hasta luego!")
                break
                
            else:
                print("\nOpción no válida. Por favor seleccione un número entre 1 y 7.")
                
        except ValueError:
            print("\nError: por favor ingrese un número válido.")
        
        input("\nPresione Enter para continuar...")

if __name__ == "__main__":
    main()
