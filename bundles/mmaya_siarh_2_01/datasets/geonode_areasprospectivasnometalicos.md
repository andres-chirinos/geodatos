---
type: "Dataset"
title: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Áreas Prospectivas no Metálicos"
description: "PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la información relevante de áreas con prospectivas no metálicos, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_siarh_2"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_areasprospectivasnometalicos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_areasprospectivasnometalicos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_areasprospectivasnometalicos/metadata.json"
    title: "Metadatos de geonode:areasprospectivasnometalicos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_areasprospectivasnometalicos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Áreas Prospectivas no Metálicos"
    alt_label:
      - "geonode:areasprospectivasnometalicos"
      - "geodatosbolivia_mmaya_siarh_2_geonode_areasprospectivasnometalicos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_areasprospectivasnometalicos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 70649
      sha256: "d5a53689bc1fbc05d8ffe3144564e05c6e1b5d476b7a020ed3159ca0acdba860"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_areasprospectivasnometalicos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 176660
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_areasprospectivasnometalicos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 41780
      sha256: "c7bfe39bac1cb324db8c4d68b40d84df106bd3d9e12c6ce2236aced4edeec40c"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_siarh_2.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_areasprospectivasnometalicos/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_areasprospectivasnometalicos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_areasprospectivasnometalicos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.195404, -17.288513, -68.041711, -16.001876]
---

# Plan Director Cuenca Katari y Lago Menor del Titicaca - Áreas Prospectivas no Metálicos

PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la información relevante de áreas con prospectivas no metálicos, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca.

## Ficha técnica

- **Capa original:** `geonode:areasprospectivasnometalicos`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_areasprospectivasnometalicos`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_areasprospectivasnometalicos)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 26
- **Extensión WGS84:** `[-69.195404, -17.288513, -68.041711, -16.001876]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_areasprospectivasnometalicos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_areasprospectivasnometalicos) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_areasprospectivasnometalicos`).
[^metadata]: Metadatos de geonode:areasprospectivasnometalicos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_areasprospectivasnometalicos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_areasprospectivasnometalicos/datapackage.json`).
