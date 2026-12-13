---
type: "Dataset"
title: "Plan Director Cuenca Río Tupiza – Curvas de Nivel 100 m"
description: "PDCRT (Plan Director Cuenca Río Tupiza). Muestra la información relevante de la topografía de la cuenca con curvas de nivel cada 100 metros en el marco del Plan Director de la Cuenca del Río Tupiza."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_curvas100"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_curvas100)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas100/metadata.json"
    title: "Metadatos de geonode:curvas100 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas100/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Tupiza – Curvas de Nivel 100 m"
    alt_label:
      - "geonode:curvas100"
      - "geodatosbolivia_mmaya_siarh_2_geonode_curvas100"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_curvas100/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 45836496
      sha256: "a2ecc24d72d57b6d10fac126bef93901d35dcfe1869a68d07645a81555cdcd1a"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_curvas100/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 117245999
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_curvas100/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 4463864
      sha256: "68eaf752f45d9aa5ff4411d66c20739705f1d049c0d5e7ebec88db2968843f64"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas100/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas100/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas100/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.320241, -21.517531, -65.657063, -21.062994]
---

# Plan Director Cuenca Río Tupiza – Curvas de Nivel 100 m

PDCRT (Plan Director Cuenca Río Tupiza). Muestra la información relevante de la topografía de la cuenca  con curvas de nivel cada 100 metros en el marco del Plan Director de la Cuenca del Río Tupiza.

## Ficha técnica

- **Capa original:** `geonode:curvas100`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_curvas100`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_curvas100)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1253
- **Extensión WGS84:** `[-66.320241, -21.517531, -65.657063, -21.062994]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas100/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_curvas100) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_curvas100`).
[^metadata]: Metadatos de geonode:curvas100 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas100/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_curvas100/datapackage.json`).
