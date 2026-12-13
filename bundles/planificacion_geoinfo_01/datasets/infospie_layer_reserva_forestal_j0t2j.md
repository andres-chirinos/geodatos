---
type: "Dataset"
title: "Reserva Forestal"
description: "El mapa presenta la distribución geográfica y los limites de las reservas forestales por municipio y la superficie que cubre el territorio nacional."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_reserva_forestal_j0t2j"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_reserva_forestal_j0t2j)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_reserva_forestal_j0t2j/metadata.json"
    title: "Metadatos de infospie:layer_reserva_forestal_j0t2j en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_reserva_forestal_j0t2j/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Reserva Forestal"
    alt_label:
      - "infospie:layer_reserva_forestal_j0t2j"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_reserva_forestal_j0t2j"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_reserva_forestal_j0t2j/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 920895
      sha256: "1f18cb7745711b0571073b629fcd68fdc3cb281df0f31c37e6522d67e388ce10"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_reserva_forestal_j0t2j/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2822823
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_reserva_forestal_j0t2j/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 155943
      sha256: "8d141b5f0a7e3ef379b9d549e29c051c7a38c4a64e3cb079233cc1b9b60b9460"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_reserva_forestal_j0t2j/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_reserva_forestal_j0t2j/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_reserva_forestal_j0t2j/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.06731, -22.630181, -60.639638, -11.851743]
---

# Reserva Forestal

El mapa presenta la distribución geográfica y los limites de las reservas forestales por municipio y la superficie que cubre el territorio nacional.

## Ficha técnica

- **Capa original:** `infospie:layer_reserva_forestal_j0t2j`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_reserva_forestal_j0t2j`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_reserva_forestal_j0t2j)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 112
- **Extensión WGS84:** `[-69.06731, -22.630181, -60.639638, -11.851743]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_reserva_forestal_j0t2j/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_reserva_forestal_j0t2j) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_reserva_forestal_j0t2j`).
[^metadata]: Metadatos de infospie:layer_reserva_forestal_j0t2j en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_reserva_forestal_j0t2j/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_reserva_forestal_j0t2j/datapackage.json`).
