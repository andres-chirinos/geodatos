---
type: "Dataset"
title: "Áreas Urbanas Homologadas"
description: "El mapa presenta las Áreas urbanas homologadas a nivel nacional. El área urbana es el cambio de uso de suelo de rural a urbano realizado por los Gobiernos Autónomos Municipales y Gobiernos Autónomo Indígena Originario Campesinos, en el marco de la política nacional y concordante con los lineamiento…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_areurb_i9zk4"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_areurb_i9zk4)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areurb_i9zk4/metadata.json"
    title: "Metadatos de infospie:layer_areurb_i9zk4 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areurb_i9zk4/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-15T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Áreas Urbanas Homologadas"
    alt_label:
      - "infospie:layer_areurb_i9zk4"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_areurb_i9zk4"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_areurb_i9zk4/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1196862
      sha256: "3d6106553303ad88898e7d4163ea299ec8aea64a5255c4ba8f349809b6fd432c"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_areurb_i9zk4/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2668652
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_areurb_i9zk4/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 115352
      sha256: "a4b6140e9ef99471bb739b3dff380da36ec17f57f95d557989420ddbce1c9b35"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areurb_i9zk4/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areurb_i9zk4/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areurb_i9zk4/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.257683, -22.780479, -57.696845, -10.199783]
---

# Áreas Urbanas Homologadas

El mapa presenta las Áreas urbanas homologadas a nivel nacional. El área urbana es el cambio de uso de suelo de rural a urbano realizado por los Gobiernos Autónomos Municipales y Gobiernos Autónomo Indígena Originario Campesinos, en el marco de la política nacional y concordante con los lineamientos y directrices y cuyo mecanismo de coordinación es la homologación. Las áreas urbanas se delimitan territorialmente cumpliendo ciertos requisitos como ser: prestación de servicios básicos, infraestructura, información demográfica, características geomorfológicas y otros que nos darán como resultado la identificación de los diferentes tipos de áreas como ser: intensiva extensiva, productiva agropecuaria urbana y de protección.

## Ficha técnica

- **Capa original:** `infospie:layer_areurb_i9zk4`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_areurb_i9zk4`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_areurb_i9zk4)[^archive]
- **Fecha de archivado:** `2026-04-15`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 568
- **Extensión WGS84:** `[-69.257683, -22.780479, -57.696845, -10.199783]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areurb_i9zk4/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_areurb_i9zk4) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_areurb_i9zk4`).
[^metadata]: Metadatos de infospie:layer_areurb_i9zk4 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areurb_i9zk4/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_areurb_i9zk4/datapackage.json`).
