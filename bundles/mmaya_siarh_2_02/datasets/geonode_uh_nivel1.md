---
type: "Dataset"
title: "Unidades Hidrograficas - Nivel 1"
description: "Limite de unidades hidrográficas nivel 1 con codificación pfafstetter"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_uh_nivel1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_uh_nivel1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_uh_nivel1/metadata.json"
    title: "Metadatos de geonode:uh_nivel1_ en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_uh_nivel1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Unidades Hidrograficas - Nivel 1"
    alt_label:
      - "geonode:uh_nivel1_"
      - "geodatosbolivia_mmaya_siarh_2_geonode_uh_nivel1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_uh_nivel1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2553287
      sha256: "4066923ee986b7fe919886d37b01f1b64553de34349875bb5f95805954e02c5f"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_uh_nivel1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8008320
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_uh_nivel1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 292668
      sha256: "524e65668042e219bd5efbd6a0ee54cb1758c6876bb4784bd5ecf7d84274abff"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_uh_nivel1/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_uh_nivel1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_uh_nivel1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644412, -22.906219, -57.454433, -9.669631]
---

# Unidades Hidrograficas - Nivel 1

Limite de unidades hidrográficas nivel 1 con codificación pfafstetter

## Ficha técnica

- **Capa original:** `geonode:uh_nivel1_`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_uh_nivel1`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_uh_nivel1)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-69.644412, -22.906219, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_uh_nivel1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_uh_nivel1) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_uh_nivel1`).
[^metadata]: Metadatos de geonode:uh_nivel1_ en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_uh_nivel1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_uh_nivel1/datapackage.json`).
