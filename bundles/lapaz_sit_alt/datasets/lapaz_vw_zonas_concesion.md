---
type: "Dataset"
title: "vw_zonas_concesion"
description: "Capa vectorial lapaz:vw_zonas_concesion de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_vw_zonas_concesion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_vw_zonas_concesion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_vw_zonas_concesion/metadata.json"
    title: "Metadatos de lapaz:vw_zonas_concesion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_vw_zonas_concesion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "vw_zonas_concesion"
    alt_label:
      - "lapaz:vw_zonas_concesion"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_vw_zonas_concesion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_vw_zonas_concesion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1439664
      sha256: "afdc856bf396dec2505f05ad3f239c1b2d210d6293d57fd55d9fefd7fb1f6150"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_vw_zonas_concesion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 27414962
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_vw_zonas_concesion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 739885
      sha256: "5044f6c7eddcd5072f215999c9ebe13349ae91fc9138bcde2bd645ab3c998e56"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_vw_zonas_concesion/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_vw_zonas_concesion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_vw_zonas_concesion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.250526, -16.609294, -67.623637, -15.496734]
---

# vw_zonas_concesion

Capa vectorial lapaz:vw_zonas_concesion de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:vw_zonas_concesion`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_vw_zonas_concesion`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_vw_zonas_concesion)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5800
- **Extensión WGS84:** `[-68.250526, -16.609294, -67.623637, -15.496734]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_vw_zonas_concesion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_vw_zonas_concesion) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_vw_zonas_concesion`).
[^metadata]: Metadatos de lapaz:vw_zonas_concesion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_vw_zonas_concesion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_vw_zonas_concesion/datapackage.json`).
