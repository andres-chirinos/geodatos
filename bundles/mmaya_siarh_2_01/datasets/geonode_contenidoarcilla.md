---
type: "Dataset"
title: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Contenido Arcilla"
description: "PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la información relevante de contenido de arcilla de la superficie de la cuenca, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_contenidoarcilla"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_contenidoarcilla)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_contenidoarcilla/metadata.json"
    title: "Metadatos de geonode:contenidoarcilla en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_contenidoarcilla/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Contenido Arcilla"
    alt_label:
      - "geonode:contenidoarcilla"
      - "geodatosbolivia_mmaya_siarh_2_geonode_contenidoarcilla"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_contenidoarcilla/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 116038
      sha256: "b972e6ad0b528f63dd38f1d0ff18ea7d04ed6637b0230e2ebeea205fb99c1f7d"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_contenidoarcilla/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 354251
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_contenidoarcilla/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 82956
      sha256: "5263a1169ac2067c92026fc19fb6971d55fa8794490a613bb4daa5b92e20cc50"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_contenidoarcilla/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_contenidoarcilla/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_contenidoarcilla/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.231505, -17.059353, -68.063617, -15.954282]
---

# Plan Director Cuenca Katari y Lago Menor del Titicaca - Contenido Arcilla

PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la información relevante de contenido de arcilla de la superficie de la cuenca, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca.

## Ficha técnica

- **Capa original:** `geonode:contenidoarcilla`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_contenidoarcilla`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_contenidoarcilla)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-69.231505, -17.059353, -68.063617, -15.954282]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_contenidoarcilla/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_contenidoarcilla) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_contenidoarcilla`).
[^metadata]: Metadatos de geonode:contenidoarcilla en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_contenidoarcilla/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_contenidoarcilla/datapackage.json`).
