---
type: "Dataset"
title: "Limites municipales"
description: "Limites referenciales municipales (2018) del Viceministerio de Autonomías"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_limite_municipios_2018_wgs"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_limite_municipios_2018_wgs)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limite_municipios_2018_wgs/metadata.json"
    title: "Metadatos de geonode:limite_municipios_2018_wgs en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limite_municipios_2018_wgs/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Limites municipales"
    alt_label:
      - "geonode:limite_municipios_2018_wgs"
      - "geodatosbolivia_mmaya_siarh_2_geonode_limite_municipios_2018_wgs"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_limite_municipios_2018_wgs/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6939939
      sha256: "94d92e1602ead25e448081edb6fa60a4da2e80a8018bce3396af438cd4448d56"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_limite_municipios_2018_wgs/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23308447
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_limite_municipios_2018_wgs/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1723074
      sha256: "425f0d0606ded3a3362ec1e7496f390d822e9eae46f9e40e001ab1417903f022"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limite_municipios_2018_wgs/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limite_municipios_2018_wgs/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limite_municipios_2018_wgs/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# Limites municipales

Limites referenciales municipales (2018) del Viceministerio de Autonomías

## Ficha técnica

- **Capa original:** `geonode:limite_municipios_2018_wgs`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_limite_municipios_2018_wgs`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_limite_municipios_2018_wgs)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 345
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limite_municipios_2018_wgs/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_limite_municipios_2018_wgs) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_limite_municipios_2018_wgs`).
[^metadata]: Metadatos de geonode:limite_municipios_2018_wgs en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limite_municipios_2018_wgs/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limite_municipios_2018_wgs/datapackage.json`).
