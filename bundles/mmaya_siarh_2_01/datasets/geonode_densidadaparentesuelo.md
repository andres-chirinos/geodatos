---
type: "Dataset"
title: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Densidad Aparente Suelo"
description: "PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la información relevante de la densidad aparente del suelo en la cuenca, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_densidadaparentesuelo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_densidadaparentesuelo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_densidadaparentesuelo/metadata.json"
    title: "Metadatos de geonode:densidadaparentesuelo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_densidadaparentesuelo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Densidad Aparente Suelo"
    alt_label:
      - "geonode:densidadaparentesuelo"
      - "geodatosbolivia_mmaya_siarh_2_geonode_densidadaparentesuelo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_densidadaparentesuelo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 89489
      sha256: "c808d1e9434d84207967ce48c97c458c6edf76e4e281d1077148a3c1ae63b4ad"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_densidadaparentesuelo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 256377
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_densidadaparentesuelo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 70542
      sha256: "0757cd59a58872acbe9b119717e297a01f49989acb279c42f04b2c04f5f90153"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_densidadaparentesuelo/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_densidadaparentesuelo/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_densidadaparentesuelo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.231505, -17.059129, -68.063639, -15.954282]
---

# Plan Director Cuenca Katari y Lago Menor del Titicaca - Densidad Aparente Suelo

PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra la información relevante de la densidad aparente del suelo en la cuenca, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca.

## Ficha técnica

- **Capa original:** `geonode:densidadaparentesuelo`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_densidadaparentesuelo`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_densidadaparentesuelo)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-69.231505, -17.059129, -68.063639, -15.954282]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_densidadaparentesuelo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_densidadaparentesuelo) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_densidadaparentesuelo`).
[^metadata]: Metadatos de geonode:densidadaparentesuelo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_densidadaparentesuelo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_densidadaparentesuelo/datapackage.json`).
