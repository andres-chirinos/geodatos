---
type: "Dataset"
title: "Área protegida Arenales Zona Norte Cochiraya D-2 - GAM Oruro"
description: "Información Geográfica del Área protegida Arenales Zona Norte Cochiraya D-2, creada a través de la Ley Municipal Nº 004/2013 de fecha 21 de diciembre 2013. Formación de arena que se encuentra al noroeste de la ciudad de Oruro, en las tierras altas de Bolivia."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_arenalescochiraya"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_arenalescochiraya)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_arenalescochiraya/metadata.json"
    title: "Metadatos de geonode:mmaya_arenalescochiraya en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_arenalescochiraya/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área protegida Arenales Zona Norte Cochiraya D-2 - GAM Oruro"
    alt_label:
      - "geonode:mmaya_arenalescochiraya"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_arenalescochiraya"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_arenalescochiraya/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2696
      sha256: "72c8536609669eb6c503c2b2db8fb0b0cf2db99ea348a02a9449eca8e3e11b22"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_arenalescochiraya/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 788
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_arenalescochiraya/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 16975
      sha256: "a2c1a066abf2ca269774bdc921473ea6be8fcd17346d15c67a0d0fff7e1c6a7e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_arenalescochiraya/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_arenalescochiraya/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_arenalescochiraya/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.14157, -17.93757, -67.130898, -17.926628]
---

# Área protegida Arenales Zona Norte Cochiraya D-2 - GAM Oruro

Información Geográfica del Área protegida Arenales Zona Norte Cochiraya D-2, creada a través de la Ley Municipal Nº 004/2013 de fecha 21 de diciembre 2013. Formación de arena que se encuentra al noroeste de la ciudad de Oruro, en las tierras altas de Bolivia.

## Ficha técnica

- **Capa original:** `geonode:mmaya_arenalescochiraya`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_arenalescochiraya`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_arenalescochiraya)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-67.14157, -17.93757, -67.130898, -17.926628]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_arenalescochiraya/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_arenalescochiraya) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_arenalescochiraya`).
[^metadata]: Metadatos de geonode:mmaya_arenalescochiraya en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_arenalescochiraya/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_arenalescochiraya/datapackage.json`).
