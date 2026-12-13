---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - Red Hídrica"
description: "PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la red hidrica y la información relevante, en el marco del Plan Director de la Cuenca Río Mizque."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_redhidrica"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_redhidrica)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_redhidrica/metadata.json"
    title: "Metadatos de geonode:redhidrica en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_redhidrica/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Mizque - Red Hídrica"
    alt_label:
      - "geonode:redhidrica"
      - "geodatosbolivia_mmaya_siarh_2_geonode_redhidrica"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_redhidrica/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 414139
      sha256: "aa668c2100a8fd6e7b12f9c188f64cea0ee1208f78a37bee4ed7577b1249abc0"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_redhidrica/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 603506
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_redhidrica/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 110596
      sha256: "f1c6df05e2bf82fffeb3c7c42ec825199df829aa5517574aa6a77ea92645f01a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_redhidrica/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_redhidrica/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_redhidrica/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.740267, -18.698277, -64.135593, -17.553314]
---

# Plan Director Cuenca Río Mizque - Red Hídrica

PDCRM (Plan Director de la Cuenca Río Mizque).  Muestra la red hidrica y la información relevante, en el marco del Plan Director de la Cuenca Río  Mizque.

## Ficha técnica

- **Capa original:** `geonode:redhidrica`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_redhidrica`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_redhidrica)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 587
- **Extensión WGS84:** `[-65.740267, -18.698277, -64.135593, -17.553314]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_redhidrica/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_redhidrica) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_redhidrica`).
[^metadata]: Metadatos de geonode:redhidrica en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_redhidrica/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_redhidrica/datapackage.json`).
