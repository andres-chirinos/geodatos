---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari - Cuencas Pedagógicas 2017"
description: "PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Muestra la cuenca pedadgogica 2017 y la informacion relevante, en el marco del plan director de la cuenca Rio Pampa Huari."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pampahuari_cuencaspedagogicas2017"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pampahuari_cuencaspedagogicas2017)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pampahuari_cuencaspedagogicas2017/metadata.json"
    title: "Metadatos de geonode:pampahuari_cuencaspedagogicas2017 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pampahuari_cuencaspedagogicas2017/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari - Cuencas Pedagógicas 2017"
    alt_label:
      - "geonode:pampahuari_cuencaspedagogicas2017"
      - "geodatosbolivia_mmaya_siarh_2_geonode_pampahuari_cuencaspedagogicas2017"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pampahuari_cuencaspedagogicas2017/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5220
      sha256: "a4070181c0f29522b5ea66e606a748bdcd608d9c108c1321b6e225c495e9c6d3"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pampahuari_cuencaspedagogicas2017/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1877
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pampahuari_cuencaspedagogicas2017/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 18534
      sha256: "7a515b5eb5a4816c0d3432855f98dd2c45403b0e928ac51158c03ab548dce551"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pampahuari_cuencaspedagogicas2017/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pampahuari_cuencaspedagogicas2017/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pampahuari_cuencaspedagogicas2017/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.879541, -19.583345, -65.825237, -19.507512]
---

# Plan Director Cuenca Río Pampa Huari - Cuencas Pedagógicas 2017

PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Muestra la cuenca pedadgogica 2017 y la informacion relevante, en el marco del plan director de la cuenca Rio Pampa Huari.

## Ficha técnica

- **Capa original:** `geonode:pampahuari_cuencaspedagogicas2017`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_pampahuari_cuencaspedagogicas2017`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pampahuari_cuencaspedagogicas2017)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-65.879541, -19.583345, -65.825237, -19.507512]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pampahuari_cuencaspedagogicas2017/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pampahuari_cuencaspedagogicas2017) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pampahuari_cuencaspedagogicas2017`).
[^metadata]: Metadatos de geonode:pampahuari_cuencaspedagogicas2017 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pampahuari_cuencaspedagogicas2017/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pampahuari_cuencaspedagogicas2017/datapackage.json`).
