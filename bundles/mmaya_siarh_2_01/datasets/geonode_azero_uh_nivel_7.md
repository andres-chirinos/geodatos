---
type: "Dataset"
title: "Plan Director Cuenca Río Azero - UH Nivel 7"
description: "PDCRA (Plan Director de la Cuenca Río Azero). Muestra la georreferenciación y la información relevante de las unidades hidrográficas nivel 7, en el marco del Plan Director de la Cuenca del Río Azero."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_uh_nivel_7"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_azero_uh_nivel_7)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_uh_nivel_7/metadata.json"
    title: "Metadatos de geonode:azero_uh_nivel_7 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_uh_nivel_7/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Azero - UH Nivel 7"
    alt_label:
      - "geonode:azero_uh_nivel_7"
      - "geodatosbolivia_mmaya_siarh_2_geonode_azero_uh_nivel_7"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_uh_nivel_7/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 94363
      sha256: "51f81e361b30fc07a05bea25defb1b00085009d465ec1802bbf7d1d10f202d94"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_uh_nivel_7/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 300005
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_azero_uh_nivel_7/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 84983
      sha256: "b06e75b6a82f74db4ba03922eb1391834929bf9b81416e2297f092208a15a30d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_uh_nivel_7/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_uh_nivel_7/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_uh_nivel_7/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.691399, -20.100376, -63.900268, -18.977275]
---

# Plan Director Cuenca Río Azero - UH Nivel 7

PDCRA (Plan Director de la Cuenca Río Azero). Muestra la georreferenciación y la información relevante de las unidades hidrográficas nivel 7, en el marco del Plan Director de la Cuenca del Río Azero.

## Ficha técnica

- **Capa original:** `geonode:azero_uh_nivel_7`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_azero_uh_nivel_7`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_uh_nivel_7)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 71
- **Extensión WGS84:** `[-64.691399, -20.100376, -63.900268, -18.977275]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_uh_nivel_7/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_azero_uh_nivel_7) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_azero_uh_nivel_7`).
[^metadata]: Metadatos de geonode:azero_uh_nivel_7 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_uh_nivel_7/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_azero_uh_nivel_7/datapackage.json`).
