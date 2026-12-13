---
type: "Dataset"
title: "Plan Director Cuenca Río Cotagaita - Caminos"
description: "PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra la georreferenciación de la red vial en el área del Plan Director de la Cuenca del Río Cotagaita."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcrco_caminos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pdcrco_caminos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrco_caminos/metadata.json"
    title: "Metadatos de geonode:pdcrco_caminos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrco_caminos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Cotagaita - Caminos"
    alt_label:
      - "geonode:pdcrco_caminos"
      - "geodatosbolivia_mmaya_siarh_2_geonode_pdcrco_caminos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcrco_caminos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 576148
      sha256: "1e50e2f8bcc4e723e26f2f774bc48b11ff5e7463623c4333bf90d620d2d23224"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcrco_caminos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1431959
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcrco_caminos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 151598
      sha256: "4dc86fe8aea053942eb46a970738b371f712f5dcf6452ed97f43d2a052c5f83d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrco_caminos/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrco_caminos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrco_caminos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.450943, -21.401853, -65.414196, -20.291938]
---

# Plan Director Cuenca Río Cotagaita - Caminos

PDCRCo (Plan Director de la Cuenca Río Cotagaita). Muestra la georreferenciación de la red vial en el área del Plan Director de la Cuenca del Río Cotagaita.

## Ficha técnica

- **Capa original:** `geonode:pdcrco_caminos`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_pdcrco_caminos`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcrco_caminos)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1218
- **Extensión WGS84:** `[-66.450943, -21.401853, -65.414196, -20.291938]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrco_caminos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pdcrco_caminos) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcrco_caminos`).
[^metadata]: Metadatos de geonode:pdcrco_caminos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrco_caminos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrco_caminos/datapackage.json`).
