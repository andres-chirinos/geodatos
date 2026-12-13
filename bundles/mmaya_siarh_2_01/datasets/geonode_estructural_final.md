---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari – Geología Estructural"
description: "PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe las formaciones la geologia estructural en la cuenca de rio pampa huari."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_estructural_final"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_estructural_final)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estructural_final/metadata.json"
    title: "Metadatos de geonode:estructural_final en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estructural_final/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari – Geología Estructural"
    alt_label:
      - "geonode:estructural_final"
      - "geodatosbolivia_mmaya_siarh_2_geonode_estructural_final"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_estructural_final/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11197
      sha256: "876291674dd090fabea8acad8501f8e5e644005471685e5e35e35e40ebae7a80"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_estructural_final/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 36274
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_estructural_final/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 40115
      sha256: "f6ed2c4b862bf7992688f25464f4ef9e0da273fee2b84635cf83055a3add45da"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estructural_final/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estructural_final/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estructural_final/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.980542, -19.673037, -65.532467, -19.279874]
---

# Plan Director Cuenca Río Pampa Huari – Geología Estructural

PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe las formaciones la geologia estructural  en la cuenca de rio pampa huari.

## Ficha técnica

- **Capa original:** `geonode:estructural_final`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_estructural_final`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_estructural_final)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 90
- **Extensión WGS84:** `[-65.980542, -19.673037, -65.532467, -19.279874]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estructural_final/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_estructural_final) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_estructural_final`).
[^metadata]: Metadatos de geonode:estructural_final en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estructural_final/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_estructural_final/datapackage.json`).
