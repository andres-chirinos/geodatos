---
type: "Dataset"
title: "Plan Director Cuenca Río Cachimayu - Ríos 50000"
description: "PDCRCa (Plan Director de la Cuenca Río Cachimayu). Muestra los rios escala 1:50.000 y la informacion relevante, en el marco del Plan Director Cuenca Rio Cachimayu."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cachimayu_rios50000"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cachimayu_rios50000)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cachimayu_rios50000/metadata.json"
    title: "Metadatos de geonode:cachimayu_rios50000 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cachimayu_rios50000/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Cachimayu - Ríos 50000"
    alt_label:
      - "geonode:cachimayu_rios50000"
      - "geodatosbolivia_mmaya_siarh_2_geonode_cachimayu_rios50000"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cachimayu_rios50000/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 575571
      sha256: "d21bf7d87287bc1d1e90fe4ab3014b2667481e43a3ccb955d9cf54d4f0add516"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cachimayu_rios50000/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1295349
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cachimayu_rios50000/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 145785
      sha256: "969ba519cb87b0e913c4f0a78dd1dcaacad7a6a4c99e2fd2f6d5fe4d2689a87c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cachimayu_rios50000/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cachimayu_rios50000/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cachimayu_rios50000/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.8583, -19.313293, -65.170573, -18.704168]
---

# Plan Director Cuenca Río Cachimayu - Ríos 50000

PDCRCa (Plan Director de la Cuenca Río Cachimayu). Muestra los rios escala 1:50.000 y la informacion relevante, en el marco del Plan Director Cuenca Rio Cachimayu.

## Ficha técnica

- **Capa original:** `geonode:cachimayu_rios50000`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_cachimayu_rios50000`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cachimayu_rios50000)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 995
- **Extensión WGS84:** `[-65.8583, -19.313293, -65.170573, -18.704168]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cachimayu_rios50000/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cachimayu_rios50000) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cachimayu_rios50000`).
[^metadata]: Metadatos de geonode:cachimayu_rios50000 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cachimayu_rios50000/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cachimayu_rios50000/datapackage.json`).
