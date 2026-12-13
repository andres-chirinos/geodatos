---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó - Ciudad Oruro"
description: "PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra la ubicación y el área de la ciudad de Oruro, en el marco del Plan Director de la Cuenca del Lago Poopó."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_ciudadoruro"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_ciudadoruro)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ciudadoruro/metadata.json"
    title: "Metadatos de geonode:ciudadoruro en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ciudadoruro/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó - Ciudad Oruro"
    alt_label:
      - "geonode:ciudadoruro"
      - "geodatosbolivia_mmaya_siarh_2_geonode_ciudadoruro"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_ciudadoruro/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 23312
      sha256: "25e3d4ae392a10cc8f535b9f9cb2564a61127938e7f6efbb8a44f04079060b61"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_ciudadoruro/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 56554
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_ciudadoruro/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 31574
      sha256: "987f6ab4a86908a1807b3ddb6414ff096781e22bff971a66b70698988e8acd08"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ciudadoruro/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ciudadoruro/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ciudadoruro/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.145523, -18.019494, -67.031488, -17.898424]
---

# Plan Director Cuenca Lago Poopó - Ciudad Oruro

PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra la ubicación y el área de la ciudad de Oruro, en el marco del Plan Director de la Cuenca del Lago Poopó.

## Ficha técnica

- **Capa original:** `geonode:ciudadoruro`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_ciudadoruro`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_ciudadoruro)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-67.145523, -18.019494, -67.031488, -17.898424]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ciudadoruro/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_ciudadoruro) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_ciudadoruro`).
[^metadata]: Metadatos de geonode:ciudadoruro en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ciudadoruro/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_ciudadoruro/datapackage.json`).
