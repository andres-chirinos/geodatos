---
type: "Dataset"
title: "Deforestación 2020"
description: "El mapa presenta la superficie en hectáreas (ha) de deforestación en el año 2020, con el fin de realizar un seguimiento y monitoreo de la pérdida de bosque en el territorio nacional."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2020_6jo2g"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2020_6jo2g)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_2020_6jo2g/metadata.json"
    title: "Metadatos de infospie:layer_deforestacion_2020_6jo2g en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_2020_6jo2g/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Deforestación 2020"
    alt_label:
      - "infospie:layer_deforestacion_2020_6jo2g"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2020_6jo2g"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2020_6jo2g/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11128184
      sha256: "055d98527750b242074c1ac28c6b730995d90b9b73e69a6aa72b471c6f22bc02"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2020_6jo2g/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 141587501
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2020_6jo2g/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 7223443
      sha256: "9cff3a582ff75dee57230b9a8671bc1bde7810892a33420804ef8108ed4cb40f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_2020_6jo2g/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_2020_6jo2g/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_2020_6jo2g/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.567602, -22.867155, -57.495592, -9.683479]
---

# Deforestación 2020

El mapa presenta la superficie en hectáreas (ha) de deforestación en el año 2020, con el fin de realizar un seguimiento y monitoreo de la pérdida de bosque en el territorio nacional.

## Ficha técnica

- **Capa original:** `infospie:layer_deforestacion_2020_6jo2g`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2020_6jo2g`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2020_6jo2g)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 207945
- **Extensión WGS84:** `[-69.567602, -22.867155, -57.495592, -9.683479]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_2020_6jo2g/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2020_6jo2g) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_2020_6jo2g`).
[^metadata]: Metadatos de infospie:layer_deforestacion_2020_6jo2g en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_2020_6jo2g/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_2020_6jo2g/datapackage.json`).
