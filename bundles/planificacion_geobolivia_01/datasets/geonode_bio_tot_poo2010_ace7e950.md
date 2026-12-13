---
type: "Dataset"
title: "Totorales de la Cuenca del Lago Poopó (2010)"
description: "Representa la cobertura vegetal de totorales existente en el año 2010."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_bio_tot_poo2010_ace7e950"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_bio_tot_poo2010_ace7e950)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bio_tot_poo2010_ace7e950/metadata.json"
    title: "Metadatos de geonode:bio_tot_poo2010_ace7e950 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bio_tot_poo2010_ace7e950/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Totorales de la Cuenca del Lago Poopó (2010)"
    alt_label:
      - "geonode:bio_tot_poo2010_ace7e950"
      - "geodatosbolivia_planificacion_geobolivia_geonode_bio_tot_poo2010_ace7e950"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_bio_tot_poo2010_ace7e950/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4174793
      sha256: "fbb0b5ba15f2da3049b37c95362422ee95c9d37ee8f5305b342678e331b39464"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_bio_tot_poo2010_ace7e950/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10899030
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_bio_tot_poo2010_ace7e950/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 556111
      sha256: "766a0dc68a9ab82cbe4cc6f659443e80a73871d4cefbed53214b86247cde9a56"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bio_tot_poo2010_ace7e950/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bio_tot_poo2010_ace7e950/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bio_tot_poo2010_ace7e950/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.331756, -18.605185, -67.030184, -18.005195]
---

# Totorales de la Cuenca del Lago Poopó (2010)

Representa la cobertura vegetal de totorales existente en el año 2010.

## Ficha técnica

- **Capa original:** `geonode:bio_tot_poo2010_ace7e950`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_bio_tot_poo2010_ace7e950`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_bio_tot_poo2010_ace7e950)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-67.331756, -18.605185, -67.030184, -18.005195]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bio_tot_poo2010_ace7e950/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_bio_tot_poo2010_ace7e950) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_bio_tot_poo2010_ace7e950`).
[^metadata]: Metadatos de geonode:bio_tot_poo2010_ace7e950 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bio_tot_poo2010_ace7e950/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_bio_tot_poo2010_ace7e950/datapackage.json`).
