---
type: "Dataset"
title: "vw_FamiliasPredioGeom"
description: "Capa vectorial lapaz:vw_FamiliasPredioGeom de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_vw_familiasprediogeom"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_vw_familiasprediogeom)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_vw_familiasprediogeom/metadata.json"
    title: "Metadatos de lapaz:vw_FamiliasPredioGeom en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_vw_familiasprediogeom/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "vw_FamiliasPredioGeom"
    alt_label:
      - "lapaz:vw_FamiliasPredioGeom"
      - "geodatosbolivia_lapaz_sit_alt_lapaz_vw_familiasprediogeom"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_vw_familiasprediogeom/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 24947
      sha256: "6928c2dd36cbc034432b76705be8ef7e923439cf1455b2f0a7d8264b43132a2d"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_vw_familiasprediogeom/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 239387
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_lapaz_vw_familiasprediogeom/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 32531
      sha256: "0ddaf930eea3a3ce9547eee7651ff0bac14e295d1a3b64b3970d6ee33abc4c53"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_vw_familiasprediogeom/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_vw_familiasprediogeom/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_vw_familiasprediogeom/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.125529, -16.520982, -68.120069, -16.516634]
---

# vw_FamiliasPredioGeom

Capa vectorial lapaz:vw_FamiliasPredioGeom de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `lapaz:vw_FamiliasPredioGeom`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_lapaz_vw_familiasprediogeom`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_vw_familiasprediogeom)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 559
- **Extensión WGS84:** `[-68.125529, -16.520982, -68.120069, -16.516634]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_vw_familiasprediogeom/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_lapaz_vw_familiasprediogeom) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_lapaz_vw_familiasprediogeom`).
[^metadata]: Metadatos de lapaz:vw_FamiliasPredioGeom en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_vw_familiasprediogeom/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/lapaz_vw_familiasprediogeom/datapackage.json`).
