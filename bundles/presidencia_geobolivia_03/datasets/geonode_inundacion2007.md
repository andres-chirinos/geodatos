---
type: "Dataset"
title: "Mapa de zonas afectadas por inundaciones en la cuenca del río mamoré y sus afluentes, 2007"
description: "El presente espaciomapa representa las zonas afectadas por inundaciones en la cuenca del río Mamoré y sus afluentes, especialmente causados por efectos del Fenómeno del niño, como las inundaciones, desborde de ríos, deslizamientos por lluvias, etc. Elaborado por el Instituto Nacional de Reforma Agr…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_inundacion2007"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_inundacion2007)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_inundacion2007/metadata.json"
    title: "Metadatos de geonode:inundacion2007 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_inundacion2007/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de zonas afectadas por inundaciones en la cuenca del río mamoré y sus afluentes, 2007"
    alt_label:
      - "geonode:inundacion2007"
      - "geodatosbolivia_presidencia_geobolivia_geonode_inundacion2007"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_inundacion2007/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 494181
      sha256: "fedd4960ab0e1e169dd451fc45c15f8951c913531fab95880d0df16deebcb07e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_inundacion2007/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1272298
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_inundacion2007/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 113900
      sha256: "1d9f7efee33bf59e9fef72a553c651849cacddd39fbc0fd3e324fccfcc6c5b3a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_inundacion2007/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_inundacion2007/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_inundacion2007/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.931156, -18.059975, -62.614086, -11.706137]
---

# Mapa de zonas afectadas por inundaciones en la cuenca del río mamoré y sus afluentes, 2007

El presente espaciomapa representa las zonas afectadas por inundaciones en la cuenca del río Mamoré y sus afluentes, especialmente causados por efectos del Fenómeno del niño, como las inundaciones, desborde de ríos, deslizamientos  por lluvias, etc.  Elaborado por el Instituto Nacional de Reforma Agraria en el año 2007 a escala 1:250000.

## Ficha técnica

- **Capa original:** `geonode:inundacion2007`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_inundacion2007`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_inundacion2007)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-66.931156, -18.059975, -62.614086, -11.706137]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_inundacion2007/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_inundacion2007) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_inundacion2007`).
[^metadata]: Metadatos de geonode:inundacion2007 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_inundacion2007/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_inundacion2007/datapackage.json`).
