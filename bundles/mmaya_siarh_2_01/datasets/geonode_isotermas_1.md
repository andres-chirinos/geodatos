---
type: "Dataset"
title: "Plan Director Cuenca Río Rocha – Isotermas"
description: "PDCRR (Plan Director de la Cuenca Río Rocha). Muestra las lineas Isotermas y la información relevante, en el marco del Plan Director de la Cuenca Río Rocha."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_isotermas_1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_isotermas_1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_isotermas_1/metadata.json"
    title: "Metadatos de geonode:isotermas_1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_isotermas_1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Rocha – Isotermas"
    alt_label:
      - "geonode:isotermas_1"
      - "geodatosbolivia_mmaya_siarh_2_geonode_isotermas_1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_isotermas_1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 94321
      sha256: "564f283098e9cd987fe6ec7e26778135642fb361f1fa24954d860a3844e7b6de"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_isotermas_1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 233348
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_isotermas_1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 44019
      sha256: "7d02592d99458ef22bf7b149abeef0542932b436c8a7877cd59ae874ad844c9f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_isotermas_1/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_isotermas_1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_isotermas_1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.53136, -17.807601, -65.615904, -17.238916]
---

# Plan Director Cuenca Río Rocha – Isotermas

PDCRR (Plan Director de la Cuenca Río Rocha). Muestra las lineas Isotermas y la información relevante, en el marco del Plan Director de la Cuenca Río Rocha.

## Ficha técnica

- **Capa original:** `geonode:isotermas_1`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_isotermas_1`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_isotermas_1)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-66.53136, -17.807601, -65.615904, -17.238916]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_isotermas_1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_isotermas_1) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_isotermas_1`).
[^metadata]: Metadatos de geonode:isotermas_1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_isotermas_1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_isotermas_1/datapackage.json`).
