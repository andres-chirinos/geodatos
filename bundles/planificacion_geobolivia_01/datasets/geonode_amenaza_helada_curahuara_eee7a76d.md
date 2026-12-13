---
type: "Dataset"
title: "Amenaza helada curahuara"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_helada_curahuara_eee7a76d"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_amenaza_helada_curahuara_eee7a76d)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_helada_curahuara_eee7a76d/metadata.json"
    title: "Metadatos de geonode:amenaza_helada_curahuara_eee7a76d en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_helada_curahuara_eee7a76d/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Amenaza helada curahuara"
    alt_label:
      - "geonode:amenaza_helada_curahuara_eee7a76d"
      - "geodatosbolivia_planificacion_geobolivia_geonode_amenaza_helada_curahuara_eee7a76d"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_helada_curahuara_eee7a76d/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 61259
      sha256: "42c35ee52c688f4dad22414e1635ed4a8eafe297469acbc8a2a0c2de512bdb96"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_helada_curahuara_eee7a76d/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 161966
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_helada_curahuara_eee7a76d/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 38517
      sha256: "a572d2f4b6046dfd5add438530c05dad9a5dc9c8e173ad942d25e0a852e346eb"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_helada_curahuara_eee7a76d/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_helada_curahuara_eee7a76d/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_helada_curahuara_eee7a76d/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.141227, -18.267675, -68.289231, -17.590122]
---

# Amenaza helada curahuara

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:amenaza_helada_curahuara_eee7a76d`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_amenaza_helada_curahuara_eee7a76d`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_helada_curahuara_eee7a76d)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-69.141227, -18.267675, -68.289231, -17.590122]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_helada_curahuara_eee7a76d/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_amenaza_helada_curahuara_eee7a76d) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_amenaza_helada_curahuara_eee7a76d`).
[^metadata]: Metadatos de geonode:amenaza_helada_curahuara_eee7a76d en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_helada_curahuara_eee7a76d/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_amenaza_helada_curahuara_eee7a76d/datapackage.json`).
