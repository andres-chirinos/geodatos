---
type: "Dataset"
title: "Plan Director Cuenca Rio Tupiza - Limite Cuenca"
description: "PDCRT (Plan Director de la Cuenca Río Tupiza). Muestra los Límites de la Unidad Hidrográfica del Plan Director de la Cuenca del Río Tupiza."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_tupiza"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_tupiza)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_tupiza/metadata.json"
    title: "Metadatos de geonode:cuenca_rio_tupiza en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_tupiza/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Rio Tupiza - Limite Cuenca"
    alt_label:
      - "geonode:cuenca_rio_tupiza"
      - "geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_tupiza"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_tupiza/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 163666
      sha256: "35e1462655dafb3c4a589486cc31677b30a658ce86e44ab1061bc81aeb6ac65d"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_tupiza/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 439688
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_tupiza/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 44454
      sha256: "6854a08bb6adeb72deb6a16780c15de1674e74724deaf8524ef525390a6c042e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_tupiza/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_tupiza/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_tupiza/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.32178, -21.517297, -65.657074, -21.061343]
---

# Plan Director Cuenca Rio Tupiza - Limite Cuenca

PDCRT (Plan Director de la Cuenca Río Tupiza). Muestra los Límites de la Unidad Hidrográfica del Plan Director de la Cuenca del Río Tupiza.

## Ficha técnica

- **Capa original:** `geonode:cuenca_rio_tupiza`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_tupiza`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_tupiza)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-66.32178, -21.517297, -65.657074, -21.061343]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_tupiza/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_tupiza) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuenca_rio_tupiza`).
[^metadata]: Metadatos de geonode:cuenca_rio_tupiza en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_tupiza/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_rio_tupiza/datapackage.json`).
