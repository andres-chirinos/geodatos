---
type: "Dataset"
title: "Rutas de recoleccion de basura mayor"
description: "Rutas de mayor recoleccion de basura con mayor volumen"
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
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_rutas_recoleccion_basura_selec"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_rutas_recoleccion_basura_selec)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rutas_recoleccion_basura_selec/metadata.json"
    title: "Metadatos de sit:rutas_recoleccion_basura_selec en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rutas_recoleccion_basura_selec/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-26T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Rutas de recoleccion de basura mayor"
    alt_label:
      - "sit:rutas_recoleccion_basura_selec"
      - "geodatosbolivia_lapaz_sit_alt_sit_rutas_recoleccion_basura_selec"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_rutas_recoleccion_basura_selec/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 221120
      sha256: "7224439d99ade96e0042e0e3a78ab3816e6a976bab226ecaaf034abda734243f"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_rutas_recoleccion_basura_selec/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 598338
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sit_rutas_recoleccion_basura_selec/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 97224
      sha256: "0330378dd43dda7c7186d508dff10246985e7a78723161f91e236965a0c57dc0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rutas_recoleccion_basura_selec/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rutas_recoleccion_basura_selec/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rutas_recoleccion_basura_selec/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.165035, -16.602511, -68.019137, -16.463718]
---

# Rutas de recoleccion de basura mayor

Rutas de mayor recoleccion de basura con mayor volumen

## Ficha técnica

- **Capa original:** `sit:rutas_recoleccion_basura_selec`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sit_rutas_recoleccion_basura_selec`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_rutas_recoleccion_basura_selec)[^archive]
- **Fecha de archivado:** `2026-08-26`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 128
- **Extensión WGS84:** `[-68.165035, -16.602511, -68.019137, -16.463718]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rutas_recoleccion_basura_selec/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sit_rutas_recoleccion_basura_selec) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sit_rutas_recoleccion_basura_selec`).
[^metadata]: Metadatos de sit:rutas_recoleccion_basura_selec en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rutas_recoleccion_basura_selec/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sit_rutas_recoleccion_basura_selec/datapackage.json`).
