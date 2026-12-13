---
type: "Dataset"
title: "Mapa de áreas y predios afectados por la inundacion provocada por el fenómeno de la niña_ 2007 - 2008"
description: "El mapa muestra una cuantificación de las superficies de áreas y predios afectados por las inundaciones causadas por el fenómeno de la Niña en el periodo 2007 - 2008. Como antecedente se tiene el espacio-mapa elaborado por el INRA el año 2007 de los predios afectados por el fenómeno del Niño. Por s…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_inundacion_2008"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_inundacion_2008)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_inundacion_2008/metadata.json"
    title: "Metadatos de geonode:inundacion_2008 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_inundacion_2008/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de áreas y predios afectados por la inundacion provocada por el fenómeno de la niña_ 2007 - 2008"
    alt_label:
      - "geonode:inundacion_2008"
      - "geodatosbolivia_presidencia_geobolivia_geonode_inundacion_2008"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_inundacion_2008/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 525110
      sha256: "f8aa5127e91772781c726cdb6d022915c0fa0f3a0a026a5d5c7b184fc8ffd42a"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_inundacion_2008/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1179706
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_inundacion_2008/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 129947
      sha256: "c687c9248494eff70823e894fc00d040f2d3082a7fd6603f6ae9ae64a0e5127d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_inundacion_2008/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_inundacion_2008/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_inundacion_2008/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.620036, -18.93805, -61.177402, -11.706678]
---

# Mapa de áreas y predios afectados por la inundacion provocada por el fenómeno de la niña_ 2007 - 2008

El mapa muestra una cuantificación de las superficies de áreas y predios afectados por las inundaciones causadas por el fenómeno de la Niña en el periodo 2007 - 2008. Como antecedente se tiene el espacio-mapa elaborado por el INRA el año 2007 de los predios afectados por el fenómeno del Niño. Por su parte el SUNIT dispuso de un equipo de personal técnico especializado para ejecución de las actividades del trabajo de campo para la definición del perímetro de las zonas afectadas por las inundaciones en la cuenca del Rió Mamoré y sus afluentes. Elaborado por Unidad Técnica Nacional de Información de la Tierra (SUNIT) en el año 2008 a escala 1:250000.

## Ficha técnica

- **Capa original:** `geonode:inundacion_2008`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_inundacion_2008`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_inundacion_2008)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 26
- **Extensión WGS84:** `[-67.620036, -18.93805, -61.177402, -11.706678]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_inundacion_2008/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_inundacion_2008) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_inundacion_2008`).
[^metadata]: Metadatos de geonode:inundacion_2008 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_inundacion_2008/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_inundacion_2008/datapackage.json`).
