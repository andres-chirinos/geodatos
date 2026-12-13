---
type: "Dataset"
title: "Plan Director Cuenca Río Yapacaní - Caminos"
description: "PDCRY (Plan Director de la Cuenca Río Yapacaní). Muestra la georreferenciación e información relevante de las Vías de acceso del Plan Director de la Cuenca del Río Yapacaní."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcry_caminos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pdcry_caminos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcry_caminos/metadata.json"
    title: "Metadatos de geonode:pdcry_caminos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcry_caminos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Yapacaní - Caminos"
    alt_label:
      - "geonode:pdcry_caminos"
      - "geodatosbolivia_mmaya_siarh_2_geonode_pdcry_caminos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcry_caminos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1426088
      sha256: "a8d3c5bd5d8dfe8d906f44f857e0126189ccb002606b69af704da9a66a89eb76"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcry_caminos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4285021
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcry_caminos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 304312
      sha256: "364c812a8365eb887e18b54b23e8a573ca14a38faabda11dd480dfb1d3994206"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcry_caminos/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcry_caminos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcry_caminos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.424344, -18.559932, -63.460368, -16.170988]
---

# Plan Director Cuenca Río Yapacaní - Caminos

PDCRY (Plan Director de la Cuenca Río Yapacaní). Muestra la georreferenciación e información relevante de las Vías de acceso del Plan Director de la Cuenca del Río Yapacaní.

## Ficha técnica

- **Capa original:** `geonode:pdcry_caminos`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_pdcry_caminos`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcry_caminos)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4107
- **Extensión WGS84:** `[-64.424344, -18.559932, -63.460368, -16.170988]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcry_caminos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pdcry_caminos) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcry_caminos`).
[^metadata]: Metadatos de geonode:pdcry_caminos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcry_caminos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcry_caminos/datapackage.json`).
