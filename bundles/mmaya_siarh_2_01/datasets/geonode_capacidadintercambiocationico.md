---
type: "Dataset"
title: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Capacidad Intercambio Cationico"
description: "PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la ubicación y la información relevante de la capacidad intercambio cationico de suelo en la cuenca, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_capacidadintercambiocationico"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_capacidadintercambiocationico)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capacidadintercambiocationico/metadata.json"
    title: "Metadatos de geonode:capacidadintercambiocationico en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capacidadintercambiocationico/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Capacidad Intercambio Cationico"
    alt_label:
      - "geonode:capacidadintercambiocationico"
      - "geodatosbolivia_mmaya_siarh_2_geonode_capacidadintercambiocationico"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_capacidadintercambiocationico/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 69496
      sha256: "4c394b35a254128ec7d9cd4995250d817b3c3ec5c2c16b919ac0c93f7aa7037c"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_capacidadintercambiocationico/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 176762
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_capacidadintercambiocationico/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 55464
      sha256: "56d81814f6e506738f763062a60b20dac636bc64c497d485e472db5f10ea409d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capacidadintercambiocationico/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capacidadintercambiocationico/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capacidadintercambiocationico/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.231505, -17.059129, -68.063639, -15.954282]
---

# Plan Director Cuenca Katari y Lago Menor del Titicaca - Capacidad Intercambio Cationico

PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la ubicación y la información relevante de la capacidad intercambio cationico de suelo en la cuenca, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca.

## Ficha técnica

- **Capa original:** `geonode:capacidadintercambiocationico`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_capacidadintercambiocationico`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_capacidadintercambiocationico)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 4
- **Extensión WGS84:** `[-69.231505, -17.059129, -68.063639, -15.954282]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capacidadintercambiocationico/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_capacidadintercambiocationico) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_capacidadintercambiocationico`).
[^metadata]: Metadatos de geonode:capacidadintercambiocationico en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capacidadintercambiocationico/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capacidadintercambiocationico/datapackage.json`).
