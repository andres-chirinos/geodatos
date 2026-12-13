---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - Curvas 100m"
description: "PDCRM (Plan Director de la Cuenca Río Mizque). Muestra las curvas de nivel cada 100 metros, en el marco del Plan Director de la Cuenca Río Mizque."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_curvas100_1"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_curvas100_1)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas100_1/metadata.json"
    title: "Metadatos de geonode:curvas100_1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas100_1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Mizque - Curvas 100m"
    alt_label:
      - "geonode:curvas100_1"
      - "geodatosbolivia_mmaya_siarh_2_geonode_curvas100_1"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_curvas100_1/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 22648538
      sha256: "c1fed24651faac48b54765c482f58f0c64730996ee0738baa6dca1fff1d978ed"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_curvas100_1/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 43815285
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_curvas100_1/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 4529947
      sha256: "9a9777cb234eb3cd732bfcad71fea95fe530e41b4c39c9561f01cef7869b7dc6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas100_1/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas100_1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas100_1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.791447, -18.734147, -64.111145, -17.493581]
---

# Plan Director Cuenca Río Mizque - Curvas 100m

PDCRM (Plan Director de la Cuenca Río Mizque).  Muestra las curvas de nivel cada 100 metros, en el marco del Plan Director de la Cuenca Río  Mizque.

## Ficha técnica

- **Capa original:** `geonode:curvas100_1`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_curvas100_1`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_curvas100_1)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 4138
- **Extensión WGS84:** `[-65.791447, -18.734147, -64.111145, -17.493581]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas100_1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_curvas100_1) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_curvas100_1`).
[^metadata]: Metadatos de geonode:curvas100_1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas100_1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas100_1/datapackage.json`).
