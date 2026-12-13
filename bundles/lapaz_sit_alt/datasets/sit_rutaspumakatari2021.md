---
type: "Dataset"
title: "Rutas Pumakatari 2021"
description: "Capa vectorial sit:rutaspumakatari2021 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_rutaspumakatari2021"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_rutaspumakatari2021)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rutaspumakatari2021/metadata.json"
    title: "Metadatos de sit:rutaspumakatari2021 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rutaspumakatari2021/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Rutas Pumakatari 2021"
    alt_label:
      - "sit:rutaspumakatari2021"
      - "geodatosbolivia_lapaz_sit_alt_sit_rutaspumakatari2021"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_rutaspumakatari2021/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 69984
      sha256: "cafb7288a3070c08de0a4e44f3208ad20325a535c8e87fe24f104ebc11c44050"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_rutaspumakatari2021/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 204644
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_rutaspumakatari2021/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 52533
      sha256: "d7b09be14bd1c4263ea02628828c88f38f4705af58eb250aabdd119d1e2bf9f8"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rutaspumakatari2021/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rutaspumakatari2021/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rutaspumakatari2021/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.169, -16.600986, -68.036574, -16.442655]
---

# Rutas Pumakatari 2021

Capa vectorial sit:rutaspumakatari2021 de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `sit:rutaspumakatari2021`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_rutaspumakatari2021`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_rutaspumakatari2021)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 20
- **Extensión WGS84:** `[-68.169, -16.600986, -68.036574, -16.442655]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rutaspumakatari2021/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_rutaspumakatari2021) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_rutaspumakatari2021`).
[^metadata]: Metadatos de sit:rutaspumakatari2021 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rutaspumakatari2021/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rutaspumakatari2021/datapackage.json`).
