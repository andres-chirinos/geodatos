---
type: "Dataset"
title: "Ubicación de Servicios Legales Integrales Municipales (2015)"
description: "Información geoespacial de las direcciones, teléfonos y datos de los principales Servicios Legales Integrales (SLIM) que brindan servicios de atención en casos de violencia hacia las mujeres y trata de personas en Bolivia. Elaborado por La Alianza Libres Sin Violencia una iniciativa interinstitucio…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_slim_632bf821"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_slim_632bf821)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_slim_632bf821/metadata.json"
    title: "Metadatos de geonode:slim_632bf821 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_slim_632bf821/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ubicación de Servicios Legales Integrales Municipales (2015)"
    alt_label:
      - "geonode:slim_632bf821"
      - "geodatosbolivia_planificacion_geobolivia_geonode_slim_632bf821"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_slim_632bf821/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 22035
      sha256: "e56cdffd6c98fa25867589efb254180be6ef467fc11feca74a3065c51972e5ca"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_slim_632bf821/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 117772
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_slim_632bf821/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 29010
      sha256: "69f208b3973fe3dae454a7e4f053c63c265d7c0c0097c95df08db791073e78b5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_slim_632bf821/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_slim_632bf821/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_slim_632bf821/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.2523, -22.7323, -58.4053, -10.92776]
---

# Ubicación de Servicios Legales Integrales Municipales (2015)

Información geoespacial de las direcciones, teléfonos y datos de los principales Servicios Legales Integrales (SLIM) que brindan servicios de atención en casos de violencia hacia las mujeres y trata de personas en Bolivia. Elaborado por La Alianza Libres Sin Violencia una iniciativa interinstitucional conformada por más de 50 organizaciones e instituciones de la sociedad civil que llevan décadas luchando por los derechos de las mujeres bolivianas, con datos actualizados a septiembre de 2015.

## Ficha técnica

- **Capa original:** `geonode:slim_632bf821`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_slim_632bf821`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_slim_632bf821)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 246
- **Extensión WGS84:** `[-69.2523, -22.7323, -58.4053, -10.92776]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_slim_632bf821/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_slim_632bf821) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_slim_632bf821`).
[^metadata]: Metadatos de geonode:slim_632bf821 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_slim_632bf821/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_slim_632bf821/datapackage.json`).
