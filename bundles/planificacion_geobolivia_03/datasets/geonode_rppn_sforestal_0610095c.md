---
type: "Dataset"
title: "Reserva privada patrimonio natural - Superintendencia Forestal, Bolivia (2002)"
description: "Información geoespacial de las reservas privadas patrimoniales naturales de Bolivia, en ese contexto, el establecimiento de áreas protegidas en tierras de propiedad privada es una opción muy importante para complementar el sistema de áreas protegidas existentes. Publicado por el Ministerio de Plani…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_rppn_sforestal_0610095c"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_rppn_sforestal_0610095c)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rppn_sforestal_0610095c/metadata.json"
    title: "Metadatos de geonode:rppn_sforestal_0610095c en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rppn_sforestal_0610095c/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Reserva privada patrimonio natural - Superintendencia Forestal, Bolivia (2002)"
    alt_label:
      - "geonode:rppn_sforestal_0610095c"
      - "geodatosbolivia_planificacion_geobolivia_geonode_rppn_sforestal_0610095c"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_rppn_sforestal_0610095c/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 32687
      sha256: "c0a8786af87bb9487a699e74f6fdcffb53b430fc52661c3d9d98611573f8b505"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_rppn_sforestal_0610095c/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 78648
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_rppn_sforestal_0610095c/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 36963
      sha256: "d654f94bc7b9e2dbdd8ac091373ab89cb49a5f3dfafa24e7692c48c6fff1aff2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rppn_sforestal_0610095c/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rppn_sforestal_0610095c/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rppn_sforestal_0610095c/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.799786, -22.241791, -60.315284, -15.897554]
---

# Reserva privada patrimonio natural - Superintendencia Forestal, Bolivia (2002)

Información geoespacial de las reservas privadas patrimoniales naturales de Bolivia, en ese contexto, el establecimiento de áreas protegidas en tierras de propiedad privada es una opción muy importante para complementar el sistema de áreas protegidas existentes. Publicado por el Ministerio de Planificación del Desarrollo en el año 2002 a escala 1:1000000.

## Ficha técnica

- **Capa original:** `geonode:rppn_sforestal_0610095c`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_rppn_sforestal_0610095c`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_rppn_sforestal_0610095c)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 47
- **Extensión WGS84:** `[-64.799786, -22.241791, -60.315284, -15.897554]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rppn_sforestal_0610095c/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_rppn_sforestal_0610095c) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_rppn_sforestal_0610095c`).
[^metadata]: Metadatos de geonode:rppn_sforestal_0610095c en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rppn_sforestal_0610095c/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_rppn_sforestal_0610095c/datapackage.json`).
