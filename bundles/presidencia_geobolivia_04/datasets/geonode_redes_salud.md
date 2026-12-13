---
type: "Dataset"
title: "Redes de Salud en Bolivia 2024"
description: "Muestra la delimitación de las redes de salud en Bolivia, presentando la estructura del sistema de salud en los distintos niveles a tiempo de responder a las exigencias emergentes de las políticas de salud del país. Elaborado por el Ministerio de Salud con datos actualizados al año 2024."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_redes_salud"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_redes_salud)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_redes_salud/metadata.json"
    title: "Metadatos de geonode:redes_salud en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_redes_salud/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Redes de Salud en Bolivia 2024"
    alt_label:
      - "geonode:redes_salud"
      - "geodatosbolivia_presidencia_geobolivia_geonode_redes_salud"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_redes_salud/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5410918
      sha256: "3e88a3d198ae8031f6171b4e2fbb203b99449c028dce525048ab031217615f0e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_redes_salud/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 13195363
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_redes_salud/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 742857
      sha256: "8e7447cee559cc92ee2d23ef9f863fe142f2f4a133f231180be4fb52e2bf665a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_redes_salud/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_redes_salud/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_redes_salud/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.64573, -22.906852, -57.454855, -9.669758]
---

# Redes de Salud en Bolivia 2024

Muestra la delimitación de las redes de salud en Bolivia, presentando la estructura del sistema de salud en los distintos niveles a tiempo de responder a las exigencias emergentes de las políticas de salud del país. Elaborado por el Ministerio de Salud con datos actualizados al año 2024.

## Ficha técnica

- **Capa original:** `geonode:redes_salud`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_redes_salud`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_redes_salud)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 106
- **Extensión WGS84:** `[-69.64573, -22.906852, -57.454855, -9.669758]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_redes_salud/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_redes_salud) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_redes_salud`).
[^metadata]: Metadatos de geonode:redes_salud en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_redes_salud/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_redes_salud/datapackage.json`).
