---
type: "Dataset"
title: "Vías Férreas en Bolivia"
description: "El mapa muestra la clasificación de la red ferroviaria a nivel nacional, proporcionando una visión detallada de su ubicación y tipo."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vias_ferreas_en_bolivia_u1b2u"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_vias_ferreas_en_bolivia_u1b2u)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vias_ferreas_en_bolivia_u1b2u/metadata.json"
    title: "Metadatos de infospie:layer_vias_ferreas_en_bolivia_u1b2u en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vias_ferreas_en_bolivia_u1b2u/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Vías Férreas en Bolivia"
    alt_label:
      - "infospie:layer_vias_ferreas_en_bolivia_u1b2u"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_vias_ferreas_en_bolivia_u1b2u"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vias_ferreas_en_bolivia_u1b2u/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 70334
      sha256: "77c47f1b765d0ef899a657172f36ea0c59df6f1e0bff060c3807f6e9c757d97b"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vias_ferreas_en_bolivia_u1b2u/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 247057
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_vias_ferreas_en_bolivia_u1b2u/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 44387
      sha256: "72d4bfcde3313296784027c2ac52521abfa64eef796f5d2d22101dd9fd60d2e0"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vias_ferreas_en_bolivia_u1b2u/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vias_ferreas_en_bolivia_u1b2u/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vias_ferreas_en_bolivia_u1b2u/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.466812, -22.082996, -57.708393, -16.288176]
---

# Vías Férreas en Bolivia

El mapa muestra la clasificación de la red ferroviaria a nivel nacional, proporcionando una visión detallada de su ubicación y tipo.

## Ficha técnica

- **Capa original:** `infospie:layer_vias_ferreas_en_bolivia_u1b2u`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_vias_ferreas_en_bolivia_u1b2u`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vias_ferreas_en_bolivia_u1b2u)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 80
- **Extensión WGS84:** `[-69.466812, -22.082996, -57.708393, -16.288176]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vias_ferreas_en_bolivia_u1b2u/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_vias_ferreas_en_bolivia_u1b2u) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_vias_ferreas_en_bolivia_u1b2u`).
[^metadata]: Metadatos de infospie:layer_vias_ferreas_en_bolivia_u1b2u en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vias_ferreas_en_bolivia_u1b2u/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_vias_ferreas_en_bolivia_u1b2u/datapackage.json`).
