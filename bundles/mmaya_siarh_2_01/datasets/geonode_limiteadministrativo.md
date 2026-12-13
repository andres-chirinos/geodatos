---
type: "Dataset"
title: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Límite Administrativo"
description: "PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra el limite administrativo y la información relevante, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_limiteadministrativo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_limiteadministrativo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limiteadministrativo/metadata.json"
    title: "Metadatos de geonode:limiteadministrativo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limiteadministrativo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Katari y Lago Menor del Titicaca - Límite Administrativo"
    alt_label:
      - "geonode:limiteadministrativo"
      - "geodatosbolivia_mmaya_siarh_2_geonode_limiteadministrativo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_limiteadministrativo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 656936
      sha256: "f68881b30962aa5b039c9e0766f87f5e1ab5fbdcfab86f43d131051f344beeac"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_limiteadministrativo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1772692
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_limiteadministrativo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 88628
      sha256: "e86096573007efdc5265c8f4d44a4aaf23a46b79bb5f0d2fc3885cc01b2b2a5a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limiteadministrativo/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limiteadministrativo/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limiteadministrativo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.645028, -17.480244, -67.997145, -10.945864]
---

# Plan Director Cuenca Katari y Lago Menor del Titicaca - Límite Administrativo

PDCKyLMT (Plan Director Cuenca Katari y Lago Menor del Titicaca). Muestra el limite administrativo y la información relevante, en el marco del Plan Director Cuenca Katari y Lago Menor del Titicaca.

## Ficha técnica

- **Capa original:** `geonode:limiteadministrativo`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_limiteadministrativo`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_limiteadministrativo)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 29
- **Extensión WGS84:** `[-69.645028, -17.480244, -67.997145, -10.945864]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limiteadministrativo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_limiteadministrativo) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_limiteadministrativo`).
[^metadata]: Metadatos de geonode:limiteadministrativo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limiteadministrativo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_limiteadministrativo/datapackage.json`).
