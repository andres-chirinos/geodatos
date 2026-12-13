---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - Proyectos Municipales, Bolivia"
description: "Muestra la ubicacion y la información relevante de los proyectos Municipales, en el marco del Plan Director de la Cuenca Río Mizque. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha septiembre de 2016."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_proymunicipal"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criomizque_proymunicipal)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_proymunicipal/metadata.json"
    title: "Metadatos de geonode:criomizque_proymunicipal en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_proymunicipal/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Mizque - Proyectos Municipales, Bolivia"
    alt_label:
      - "geonode:criomizque_proymunicipal"
      - "geodatosbolivia_presidencia_geobolivia_geonode_criomizque_proymunicipal"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_proymunicipal/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 19929
      sha256: "1c6fcbd3755e72a554dd491ca5039cb52a34c23f7407346a37140852ab6149eb"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_proymunicipal/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 75660
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_proymunicipal/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 38969
      sha256: "720be32aa3f275c6f11cc20dbb9b9266e9c1bb6f662742e4d6eef43868518df2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_proymunicipal/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_proymunicipal/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_proymunicipal/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.738504, -18.714587, -64.140287, -17.537135]
---

# Plan Director Cuenca Río Mizque - Proyectos Municipales, Bolivia

Muestra la ubicacion y la información relevante de los proyectos Municipales, en el marco del Plan Director de la Cuenca Río Mizque.  Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha septiembre de 2016.

## Ficha técnica

- **Capa original:** `geonode:criomizque_proymunicipal`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_criomizque_proymunicipal`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_proymunicipal)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 129
- **Extensión WGS84:** `[-65.738504, -18.714587, -64.140287, -17.537135]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_proymunicipal/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_criomizque_proymunicipal) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_criomizque_proymunicipal`).
[^metadata]: Metadatos de geonode:criomizque_proymunicipal en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_proymunicipal/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_criomizque_proymunicipal/datapackage.json`).
