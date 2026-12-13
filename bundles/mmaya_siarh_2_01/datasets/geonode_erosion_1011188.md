---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari – Erosión"
description: "PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe la formación de la erosión en la cuenca del rio pampa Huari elaborado en base a DEM 12,5 m, datos de SEMANHI aplicandos según la ecuación de RUSLE. Intervalo – categoría 0 - 10 tn /ha /año, Ligero 11 - 30 tn /ha / ño, Modera do 31 - 50 tn…"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_erosion_1011188"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_erosion_1011188)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_erosion_1011188/metadata.json"
    title: "Metadatos de geonode:erosion_1011188 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_erosion_1011188/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari – Erosión"
    alt_label:
      - "geonode:erosion_1011188"
      - "geodatosbolivia_mmaya_siarh_2_geonode_erosion_1011188"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_erosion_1011188/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 277548
      sha256: "1812f8aac4b71e4a21eb843f1170b492d6d0c12d86362174744acf10fa42ba37"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_erosion_1011188/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1493894
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_erosion_1011188/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 331815
      sha256: "c2d78a351ec63ab17ff9603590253dbb1eef1c12fd2aafd6c5786df7176a7ba2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_erosion_1011188/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_erosion_1011188/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_erosion_1011188/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.186831, -19.732718, -65.640772, -19.294882]
---

# Plan Director Cuenca Río Pampa Huari – Erosión

PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe la formación de la erosión en la cuenca del rio pampa Huari elaborado en base a DEM 12,5 m, datos de SEMANHI aplicandos según la ecuación de RUSLE.
    Intervalo – categoría 
    0 - 10 tn /ha /año, Ligero
    11 - 30 tn /ha / ño, Modera do
    31 - 50 tn /ha /año, Fuerte
    51 - 100 tn /ha /año, Muy fuerte
    101 - 200 tn /ha /año, Grave
    ˃ 201 tn /ha /año, Muy grave

## Ficha técnica

- **Capa original:** `geonode:erosion_1011188`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_erosion_1011188`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_erosion_1011188)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-66.186831, -19.732718, -65.640772, -19.294882]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_erosion_1011188/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_erosion_1011188) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_erosion_1011188`).
[^metadata]: Metadatos de geonode:erosion_1011188 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_erosion_1011188/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_erosion_1011188/datapackage.json`).
