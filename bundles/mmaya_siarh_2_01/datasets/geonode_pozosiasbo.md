---
type: "Dataset"
title: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Pozos SIASBO"
description: "PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la ubicación y la información relevante de pozos segun SIASBO, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pozosiasbo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pozosiasbo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozosiasbo/metadata.json"
    title: "Metadatos de geonode:pozosiasbo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozosiasbo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Pozos SIASBO"
    alt_label:
      - "geonode:pozosiasbo"
      - "geodatosbolivia_mmaya_siarh_2_geonode_pozosiasbo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pozosiasbo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 53081
      sha256: "ef407b9013bc7ac3f13437316a7fb8a0795a19f14a2710daac67faf48d25c37c"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pozosiasbo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 466963
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pozosiasbo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 42031
      sha256: "6c5840b78c08faa9ceffd4394206c968d83b6d1cc4c5969090eba1a5eda31114"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozosiasbo/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozosiasbo/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozosiasbo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.710758, -16.940945, -68.078299, -16.15931]
---

# Plan Director Cuenca Katari y Lago Menor del Titicaca - Pozos SIASBO

PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la ubicación y la información relevante de pozos segun SIASBO, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca.

## Ficha técnica

- **Capa original:** `geonode:pozosiasbo`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_pozosiasbo`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pozosiasbo)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 428
- **Extensión WGS84:** `[-68.710758, -16.940945, -68.078299, -16.15931]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozosiasbo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pozosiasbo) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pozosiasbo`).
[^metadata]: Metadatos de geonode:pozosiasbo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozosiasbo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pozosiasbo/datapackage.json`).
