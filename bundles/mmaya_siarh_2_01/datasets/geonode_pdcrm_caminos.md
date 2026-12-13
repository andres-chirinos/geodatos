---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - Caminos"
description: "PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la georreferenciación de la red vial en el área del Plan Director de la Cuenca del Río Mizque. Información generada a partir de las Cartas Topográficas del IGM."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcrm_caminos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pdcrm_caminos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrm_caminos/metadata.json"
    title: "Metadatos de geonode:pdcrm_caminos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrm_caminos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Mizque - Caminos"
    alt_label:
      - "geonode:pdcrm_caminos"
      - "geodatosbolivia_mmaya_siarh_2_geonode_pdcrm_caminos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcrm_caminos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3378101
      sha256: "900d02b2b9387d19cf3022eef650acce68c1183cf95fed7215d8c68d8c30cbaf"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcrm_caminos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10959542
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pdcrm_caminos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1035695
      sha256: "2de53538668b698607df720e73a4cb6d4ec48c5401d3da2df4dbfb0594c56018"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrm_caminos/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrm_caminos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrm_caminos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.764095, -18.782606, -64.112777, -17.479015]
---

# Plan Director Cuenca Río Mizque - Caminos

PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la georreferenciación de la red vial en el área del Plan Director de la Cuenca del Río Mizque. Información generada a partir de las Cartas Topográficas del IGM.

## Ficha técnica

- **Capa original:** `geonode:pdcrm_caminos`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_pdcrm_caminos`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcrm_caminos)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7178
- **Extensión WGS84:** `[-65.764095, -18.782606, -64.112777, -17.479015]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrm_caminos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pdcrm_caminos) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pdcrm_caminos`).
[^metadata]: Metadatos de geonode:pdcrm_caminos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrm_caminos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pdcrm_caminos/datapackage.json`).
