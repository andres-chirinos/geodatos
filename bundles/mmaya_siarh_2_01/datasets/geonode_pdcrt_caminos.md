---
type: "Dataset"
title: "Plan Director Cuenca Rio Tupiza - Caminos"
description: "PDCRT (Plan Director de la Cuenca Río Tupiza). Muestra la georreferenciación de la red vial en el área del Plan Director de la Cuenca del Río Tupiza."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcrt_caminos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pdcrt_caminos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrt_caminos/metadata.json"
    title: "Metadatos de geonode:pdcrt_caminos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrt_caminos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Rio Tupiza - Caminos"
    alt_label:
      - "geonode:pdcrt_caminos"
      - "geodatosbolivia_mmaya_siarh_2_geonode_pdcrt_caminos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcrt_caminos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 425719
      sha256: "12a33937eb9dfa4ddc9d7b74e781b75dd859f3f7280f0acc5fadbe9dd6fddeb6"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcrt_caminos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1074204
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcrt_caminos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 136231
      sha256: "5fae700967d18563282cb3c4a38ddf65ad188dacc55a944090f226a8af394c7b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrt_caminos/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrt_caminos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrt_caminos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.450943, -21.524656, -65.646786, -21.022922]
---

# Plan Director Cuenca Rio Tupiza - Caminos

PDCRT (Plan Director de la Cuenca Río Tupiza). Muestra la georreferenciación de la red vial en el área del Plan Director de la Cuenca del Río Tupiza.

## Ficha técnica

- **Capa original:** `geonode:pdcrt_caminos`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_pdcrt_caminos`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcrt_caminos)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1080
- **Extensión WGS84:** `[-66.450943, -21.524656, -65.646786, -21.022922]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrt_caminos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pdcrt_caminos) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcrt_caminos`).
[^metadata]: Metadatos de geonode:pdcrt_caminos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrt_caminos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrt_caminos/datapackage.json`).
