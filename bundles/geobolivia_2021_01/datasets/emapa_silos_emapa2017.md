---
type: "Dataset"
title: "Localización de Silos EMAPA, 2017"
description: "Los silos es una construcción diseñada para almacenar grano y otros materiales a granel; son parte del ciclo de acopio de la agricultura. Dato actualizado por la Empresa de Apoyo a la Producción de Alimentos (EMAPA) a marzo 2017."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_emapa.silos_emapa2017"
    title: "Ítem archivado en Archive.org (geobolivia_emapa.silos_emapa2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv"
    title: "Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv)"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2021-04-28T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Silos EMAPA, 2017"
    alt_label:
      - "emapa:silos_emapa2017"
      - "geobolivia_emapa.silos_emapa2017"
  distributions:
    - ref: "https://archive.org/download/geobolivia_emapa.silos_emapa2017/emapa:silos_emapa2017.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2878
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Localización de Silos EMAPA, 2017

Los silos es una construcción diseñada para almacenar grano y otros materiales a granel; son parte del ciclo de acopio de la agricultura. Dato actualizado por la Empresa de Apoyo a la Producción de Alimentos (EMAPA) a marzo 2017.

## Ficha técnica

- **Capa original:** `emapa:silos_emapa2017`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_emapa.silos_emapa2017`](https://archive.org/details/geobolivia_emapa.silos_emapa2017)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_emapa.silos_emapa2017) (`https://archive.org/details/geobolivia_emapa.silos_emapa2017`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
