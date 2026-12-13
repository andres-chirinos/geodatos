---
type: "Dataset"
title: "Redes de salud de Bolivia (2012)"
description: "Delimitación de las redes de salud en Bolivia, presentando la estructura del sistema de salud en los distintos niveles a tiempo de responder a las exigencias emergentes de las políticas de salud del país. Elaborado por el Ministerio de Salud y deportes con datos actualizados al año 2012."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_redesdesalud_3d6102a2"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_redesdesalud_3d6102a2)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redesdesalud_3d6102a2/metadata.json"
    title: "Metadatos de geonode:redesdesalud_3d6102a2 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redesdesalud_3d6102a2/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Redes de salud de Bolivia (2012)"
    alt_label:
      - "geonode:redesdesalud_3d6102a2"
      - "geodatosbolivia_planificacion_geobolivia_geonode_redesdesalud_3d6102a2"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_redesdesalud_3d6102a2/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4590085
      sha256: "b460b9c0841e7a2a0462d6bc11f10356040ecac1a2367c9b2c8208d833f81d4d"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_redesdesalud_3d6102a2/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 14322459
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_redesdesalud_3d6102a2/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 808118
      sha256: "2661323e6c2753487dddca498ff3fe0ca6274a742fd811477ebb635495a9de6f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redesdesalud_3d6102a2/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redesdesalud_3d6102a2/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redesdesalud_3d6102a2/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.643061, -22.902959, -57.453238, -9.666018]
---

# Redes de salud de Bolivia (2012)

Delimitación de las redes de salud en Bolivia, presentando la estructura del sistema de salud en los distintos niveles a tiempo de responder a las exigencias emergentes de las políticas de salud del país. Elaborado por el Ministerio de Salud y deportes con datos actualizados al año 2012.

## Ficha técnica

- **Capa original:** `geonode:redesdesalud_3d6102a2`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_redesdesalud_3d6102a2`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_redesdesalud_3d6102a2)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 93
- **Extensión WGS84:** `[-69.643061, -22.902959, -57.453238, -9.666018]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redesdesalud_3d6102a2/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_redesdesalud_3d6102a2) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_redesdesalud_3d6102a2`).
[^metadata]: Metadatos de geonode:redesdesalud_3d6102a2 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redesdesalud_3d6102a2/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_redesdesalud_3d6102a2/datapackage.json`).
