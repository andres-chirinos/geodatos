---
type: "Dataset"
title: "Vw_UbiPrediosCompleto"
description: "Capa vectorial ubi:Vw_UbiPrediosCompleto de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_ubi_vw_ubipredioscompleto"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_ubi_vw_ubipredioscompleto)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_vw_ubipredioscompleto/metadata.json"
    title: "Metadatos de ubi:Vw_UbiPrediosCompleto en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_vw_ubipredioscompleto/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vw_UbiPrediosCompleto"
    alt_label:
      - "ubi:Vw_UbiPrediosCompleto"
      - "geodatosbolivia_lapaz_sit_alt_ubi_vw_ubipredioscompleto"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_ubi_vw_ubipredioscompleto/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6633590
      sha256: "2d3c312f82be3713035f0f2ee8057348b9c0c81ff73d4c66d4c671a92f353d46"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_ubi_vw_ubipredioscompleto/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24925308
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_ubi_vw_ubipredioscompleto/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 709116
      sha256: "b7e37b569402408790effd830504f87842569647746771407a49745dc8bbe7f7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_vw_ubipredioscompleto/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_vw_ubipredioscompleto/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_vw_ubipredioscompleto/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170934, -16.600872, -67.656207, -15.667501]
---

# Vw_UbiPrediosCompleto

Capa vectorial ubi:Vw_UbiPrediosCompleto de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ubi:Vw_UbiPrediosCompleto`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_ubi_vw_ubipredioscompleto`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_ubi_vw_ubipredioscompleto)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 8839
- **Extensión WGS84:** `[-68.170934, -16.600872, -67.656207, -15.667501]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_vw_ubipredioscompleto/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_ubi_vw_ubipredioscompleto) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_ubi_vw_ubipredioscompleto`).
[^metadata]: Metadatos de ubi:Vw_UbiPrediosCompleto en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_vw_ubipredioscompleto/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/ubi_vw_ubipredioscompleto/datapackage.json`).
