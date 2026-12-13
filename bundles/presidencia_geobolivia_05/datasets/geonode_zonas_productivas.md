---
type: "Dataset"
title: "PDC Cuenca Alta del río La Paz - Zonas Productivas, Bolivia"
description: "Las zonas agrícolas con riego fueron identificadas a partir del mapa de uso del suelo como áreas productivas para cada municipio, se puede observar que el Municipio de Palca y Mecapaca son los que tienen mayor área de producción agrícola, mientras que Nuestra Señora de La Paz y Achocalla tienen por…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_zonas_productivas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_zonas_productivas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zonas_productivas/metadata.json"
    title: "Metadatos de geonode:zonas_productivas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zonas_productivas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "PDC Cuenca Alta del río La Paz - Zonas Productivas, Bolivia"
    alt_label:
      - "geonode:zonas_productivas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_zonas_productivas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_zonas_productivas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1871694
      sha256: "83745bf562d8d72415b0bfb69a650df0a4104481a2340d356d0c33fed95b28ae"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_zonas_productivas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4862909
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_zonas_productivas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 597749
      sha256: "6b6846fc0e93480fc666d718926f776f9feecb1e0a1a869c597593bef62ad17d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zonas_productivas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zonas_productivas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zonas_productivas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.184079, -16.826617, -67.683158, -16.392293]
---

# PDC Cuenca Alta del río La Paz - Zonas Productivas, Bolivia

Las zonas agrícolas con riego fueron identificadas a partir del mapa de uso del suelo como áreas productivas para cada municipio, se puede observar que el Municipio de Palca y Mecapaca son los que tienen mayor área de producción agrícola, mientras que Nuestra Señora de La Paz y Achocalla tienen porcentajes bajos de producción ya que son zonas con bastante crecimiento urbano. Esta información fue complementada en base a encuestas propias, como también del Diagnóstico - Municipal 2020 y Censo Agropecuario (SEDALP, 2013). Este dato fue obtenido de su geoportal del Ministerio de Medio Ambiente y Agua en fecha septiembre del 2022.

## Ficha técnica

- **Capa original:** `geonode:zonas_productivas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_zonas_productivas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_zonas_productivas)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-68.184079, -16.826617, -67.683158, -16.392293]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zonas_productivas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_zonas_productivas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_zonas_productivas`).
[^metadata]: Metadatos de geonode:zonas_productivas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zonas_productivas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_zonas_productivas/datapackage.json`).
