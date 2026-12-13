---
type: "Dataset"
title: "Vértices del RABM - Chuñuuma - GAM Coroico"
description: "Información Geográfica (Vértices) del Área Protegida Municipal a la Reserva de Agua y Bosque Montanos - Chuñuuma - Comunidad Miraflores - GAM Coroico creado mediante la Ley Municipal Nº 151/2021 de fecha 26 de marzo de 2021."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ap_m_chunuuma"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ap_m_chunuuma)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ap_m_chunuuma/metadata.json"
    title: "Metadatos de geonode:ap_m_chunuuma en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ap_m_chunuuma/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vértices del RABM - Chuñuuma - GAM Coroico"
    alt_label:
      - "geonode:ap_m_chunuuma"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ap_m_chunuuma"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ap_m_chunuuma/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7208
      sha256: "3e1f837325fa31f484d1f979bbb74df8a0c3c001609c02babe7ff03ff8530c97"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ap_m_chunuuma/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 20871
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ap_m_chunuuma/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21652
      sha256: "c89bdf09efc076143a9dbd8090c21d5696581aa7666c095d3eadd8b6188fe511"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ap_m_chunuuma/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ap_m_chunuuma/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ap_m_chunuuma/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.685376, -16.201896, -67.569867, -16.077139]
---

# Vértices del RABM - Chuñuuma - GAM Coroico

Información Geográfica (Vértices) del Área Protegida Municipal a la Reserva de Agua y Bosque Montanos - Chuñuuma - Comunidad Miraflores - GAM Coroico creado mediante la Ley Municipal Nº 151/2021 de fecha 26 de marzo de 2021.

## Ficha técnica

- **Capa original:** `geonode:ap_m_chunuuma`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ap_m_chunuuma`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ap_m_chunuuma)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 101
- **Extensión WGS84:** `[-67.685376, -16.201896, -67.569867, -16.077139]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ap_m_chunuuma/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ap_m_chunuuma) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ap_m_chunuuma`).
[^metadata]: Metadatos de geonode:ap_m_chunuuma en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ap_m_chunuuma/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ap_m_chunuuma/datapackage.json`).
