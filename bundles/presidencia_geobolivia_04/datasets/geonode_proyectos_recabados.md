---
type: "Dataset"
title: "Revisar PDC Cuenca Alta del río La Paz - Proyectos Recabados"
description: "El mapa de puntos muestra la ubicación espacial de los proyectos de riego y MIC identificados para la cuenca Alta del rio La Paz. En coordinación con técnicos Municipales se identificaron 4 proyectos EDTP y 15 ideas de proyecto en la tipología MIC, de los proyectos mencionados 13 pertenecen a Mecap…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_recabados"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_proyectos_recabados)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_recabados/metadata.json"
    title: "Metadatos de geonode:proyectos_recabados en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_recabados/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Revisar PDC Cuenca Alta del río La Paz - Proyectos Recabados"
    alt_label:
      - "geonode:proyectos_recabados"
      - "geodatosbolivia_presidencia_geobolivia_geonode_proyectos_recabados"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_recabados/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7098
      sha256: "c4ee4c28817a7d501cb001a0283af4ef77970bb6379e399dac32637b968ac899"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_recabados/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 17309
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_recabados/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 26658
      sha256: "a64f81f214ab87eab016e24f72c970b74c1f56abaececfb4d99e9933c08f0a83"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_recabados/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_recabados/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_recabados/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.176754, -16.837846, -67.863606, -16.523754]
---

# Revisar PDC Cuenca Alta del río La Paz - Proyectos Recabados

El mapa de puntos muestra la ubicación espacial de los proyectos de riego y MIC identificados para la cuenca Alta del rio La Paz. En coordinación con técnicos Municipales se identificaron 4 proyectos EDTP y 15 ideas de proyecto en la tipología MIC, de los proyectos mencionados 13 pertenecen a Mecapaca, 4 a Achocalla y 2 a Palca. Este dato fue obtenido de su geoportal del Ministerio de Medio Ambiente y Agua en fecha septiembre del 2022.

## Ficha técnica

- **Capa original:** `geonode:proyectos_recabados`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_proyectos_recabados`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_recabados)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 42
- **Extensión WGS84:** `[-68.176754, -16.837846, -67.863606, -16.523754]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_recabados/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_proyectos_recabados) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_proyectos_recabados`).
[^metadata]: Metadatos de geonode:proyectos_recabados en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_recabados/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_proyectos_recabados/datapackage.json`).
