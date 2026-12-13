---
type: "Dataset"
title: "Solicitud Levantamientos"
description: "Solicitudes de levantamientos topográficos general."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lev_levtramite"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lev_levtramite)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_levtramite/metadata.json"
    title: "Metadatos de lev:levtramite en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_levtramite/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Solicitud Levantamientos"
    alt_label:
      - "lev:levtramite"
      - "geodatosbolivia_lapaz_sit_alt_lev_levtramite"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lev_levtramite/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2920840
      sha256: "56e533a763a8efb0753e22dffd56e86bc9e7936ceb5ef69d0e2cfcab4acbc42d"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lev_levtramite/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 25277250
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lev_levtramite/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 110374
      sha256: "992edd04a618fa073781969061f43c5a410f8fec81bc3a80922c413e24633886"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_levtramite/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_levtramite/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_levtramite/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-159.232125, -85.527004, -68.011836, -16.420531]
---

# Solicitud Levantamientos

Solicitudes de levantamientos topográficos general.

## Ficha técnica

- **Capa original:** `lev:levtramite`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lev_levtramite`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lev_levtramite)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 43767
- **Extensión WGS84:** `[-159.232125, -85.527004, -68.011836, -16.420531]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_levtramite/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lev_levtramite) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lev_levtramite`).
[^metadata]: Metadatos de lev:levtramite en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_levtramite/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lev_levtramite/datapackage.json`).
