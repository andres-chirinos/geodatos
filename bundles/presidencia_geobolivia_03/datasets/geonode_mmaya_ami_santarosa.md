---
type: "Dataset"
title: "Área Modelo de Manejo Integral del Bosque de Santa Rosa del Abuná - GAM Santa Rosa del Abuná"
description: "Información geográfica del Área Modelo de Manejo Integral del Bosque de Santa Rosa del Abuná, creada mediante Ley Autonómica Municipal Nº 07/2017 de fecha 03 de abril de 2017. Ubicada entre los ríos Abuná y Orthon del municipio de Santa Rosa del Abuná del departamento de Pando."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ami_santarosa"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ami_santarosa)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ami_santarosa/metadata.json"
    title: "Metadatos de geonode:mmaya_ami_santarosa en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ami_santarosa/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Área Modelo de Manejo Integral del Bosque de Santa Rosa del Abuná - GAM Santa Rosa del Abuná"
    alt_label:
      - "geonode:mmaya_ami_santarosa"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ami_santarosa"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ami_santarosa/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 33591
      sha256: "c4faef98a0e7e937dd346936c9124ee6eeb784f1c64799224e29594c9fc9d307"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ami_santarosa/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 99582
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ami_santarosa/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 44637
      sha256: "d0dbef9f69c97011617cb579060c96bc800e305fa2952d721047320b96d09386"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ami_santarosa/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ami_santarosa/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ami_santarosa/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.574398, -11.091312, -67.10548, -10.554919]
---

# Área Modelo de Manejo Integral del Bosque de Santa Rosa del Abuná - GAM Santa Rosa del Abuná

Información geográfica del Área Modelo de Manejo Integral del Bosque de Santa Rosa del Abuná, creada mediante Ley Autonómica Municipal Nº 07/2017 de fecha 03 de abril de 2017. Ubicada entre los ríos Abuná y Orthon del municipio de Santa Rosa del Abuná del departamento de Pando.

## Ficha técnica

- **Capa original:** `geonode:mmaya_ami_santarosa`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ami_santarosa`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ami_santarosa)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-67.574398, -11.091312, -67.10548, -10.554919]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ami_santarosa/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ami_santarosa) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_ami_santarosa`).
[^metadata]: Metadatos de geonode:mmaya_ami_santarosa en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ami_santarosa/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_ami_santarosa/datapackage.json`).
