---
type: "Dataset"
title: "Límite Provincias de Perú - Sistema TDPS"
description: "Representa el límite provincial de manera referencial."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lim_pro_pe_66ed2b5a"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lim_pro_pe_66ed2b5a)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lim_pro_pe_66ed2b5a/metadata.json"
    title: "Metadatos de geonode:lim_pro_pe_66ed2b5a en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lim_pro_pe_66ed2b5a/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Límite Provincias de Perú - Sistema TDPS"
    alt_label:
      - "geonode:lim_pro_pe_66ed2b5a"
      - "geodatosbolivia_planificacion_geobolivia_geonode_lim_pro_pe_66ed2b5a"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lim_pro_pe_66ed2b5a/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 782212
      sha256: "d5560fc153abfd85b87f0e50eacc3edcf65baf0f743e09869c817e9290f6ff37"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lim_pro_pe_66ed2b5a/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1900056
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lim_pro_pe_66ed2b5a/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 135014
      sha256: "153d10269d29d412696cd0d65a73be389ab4f094dae6c01d418604cee5089371"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lim_pro_pe_66ed2b5a/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lim_pro_pe_66ed2b5a/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lim_pro_pe_66ed2b5a/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-71.118092, -18.350928, -68.814217, -13.003926]
---

# Límite Provincias de Perú - Sistema TDPS

Representa el límite provincial de manera referencial.

## Ficha técnica

- **Capa original:** `geonode:lim_pro_pe_66ed2b5a`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_lim_pro_pe_66ed2b5a`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lim_pro_pe_66ed2b5a)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 15
- **Extensión WGS84:** `[-71.118092, -18.350928, -68.814217, -13.003926]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lim_pro_pe_66ed2b5a/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lim_pro_pe_66ed2b5a) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lim_pro_pe_66ed2b5a`).
[^metadata]: Metadatos de geonode:lim_pro_pe_66ed2b5a en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lim_pro_pe_66ed2b5a/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lim_pro_pe_66ed2b5a/datapackage.json`).
