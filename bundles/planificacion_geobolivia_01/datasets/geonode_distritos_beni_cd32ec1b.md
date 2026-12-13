---
type: "Dataset"
title: "Distritos Municipio de Trinidad Departamento Beni, Bolivia (2018)"
description: "Información geoespacial de los 12 distritos del municipio de Trinidad, departamento del Beni. información obtenida del geoportal del Viceministerio de Electricidad y Energías Alternativas, dato de la Empresa Nacional de Electrificación (ENDE) del Beni, actualizado a noviembre del 2018."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_distritos_beni_cd32ec1b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_distritos_beni_cd32ec1b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distritos_beni_cd32ec1b/metadata.json"
    title: "Metadatos de geonode:distritos_beni_cd32ec1b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distritos_beni_cd32ec1b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Distritos Municipio de Trinidad Departamento Beni, Bolivia (2018)"
    alt_label:
      - "geonode:distritos_beni_cd32ec1b"
      - "geodatosbolivia_planificacion_geobolivia_geonode_distritos_beni_cd32ec1b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_distritos_beni_cd32ec1b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9275
      sha256: "f1c9eca793a58b15aa78420a5457bf7231e5a79d232068aae19f5ea310804259"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_distritos_beni_cd32ec1b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 18980
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_distritos_beni_cd32ec1b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25627
      sha256: "6a4f18c09a088e14a7fb99c1ad64c3355813babb5ad596206cd6d9846a428b9f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distritos_beni_cd32ec1b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distritos_beni_cd32ec1b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distritos_beni_cd32ec1b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.012594, -14.962654, -64.389655, -14.747795]
---

# Distritos Municipio de Trinidad Departamento Beni, Bolivia (2018)

Información geoespacial de los 12 distritos del municipio de Trinidad, departamento del Beni. información obtenida del geoportal del Viceministerio de Electricidad y Energías Alternativas, dato de la Empresa Nacional de Electrificación (ENDE) del Beni, actualizado a noviembre del 2018.

## Ficha técnica

- **Capa original:** `geonode:distritos_beni_cd32ec1b`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_distritos_beni_cd32ec1b`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_distritos_beni_cd32ec1b)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 12
- **Extensión WGS84:** `[-65.012594, -14.962654, -64.389655, -14.747795]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distritos_beni_cd32ec1b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_distritos_beni_cd32ec1b) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_distritos_beni_cd32ec1b`).
[^metadata]: Metadatos de geonode:distritos_beni_cd32ec1b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distritos_beni_cd32ec1b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_distritos_beni_cd32ec1b/datapackage.json`).
