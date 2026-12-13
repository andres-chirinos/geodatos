---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó - Sistemas Riego 2017"
description: "PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra la ubicacion y la información relevante de los sistemas de riego 2017 en la cuenca, en el marco del Plan Director de la Cuenca del Lago Poopó."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_poopo_sistemas_riego_2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_poopo_sistemas_riego_2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poopo_sistemas_riego_2017/metadata.json"
    title: "Metadatos de geonode:poopo_sistemas_riego_2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poopo_sistemas_riego_2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó - Sistemas Riego 2017"
    alt_label:
      - "geonode:poopo_sistemas_riego_2017"
      - "geodatosbolivia_mmaya_siarh_2_geonode_poopo_sistemas_riego_2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_poopo_sistemas_riego_2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 29006
      sha256: "52e8829c308186da2f414df4695d92b083f70def6a058c5dc5bf78ecc3705537"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_poopo_sistemas_riego_2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 204690
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_poopo_sistemas_riego_2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 43237
      sha256: "69f8d660426270a3b4b681b691b224afd3e3c07cfa2793cb3e85ea1324055e2c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poopo_sistemas_riego_2017/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poopo_sistemas_riego_2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poopo_sistemas_riego_2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.033417, -19.716667, -66.516667, -17.403616]
---

# Plan Director Cuenca Lago Poopó - Sistemas Riego 2017

PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra la ubicacion y la información relevante de los sistemas de riego 2017 en la cuenca, en el marco del Plan Director de la Cuenca del Lago Poopó.

## Ficha técnica

- **Capa original:** `geonode:poopo_sistemas_riego_2017`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_poopo_sistemas_riego_2017`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_poopo_sistemas_riego_2017)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 350
- **Extensión WGS84:** `[-68.033417, -19.716667, -66.516667, -17.403616]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poopo_sistemas_riego_2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_poopo_sistemas_riego_2017) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_poopo_sistemas_riego_2017`).
[^metadata]: Metadatos de geonode:poopo_sistemas_riego_2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poopo_sistemas_riego_2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_poopo_sistemas_riego_2017/datapackage.json`).
