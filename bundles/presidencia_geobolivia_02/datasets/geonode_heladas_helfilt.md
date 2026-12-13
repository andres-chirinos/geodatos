---
type: "Dataset"
title: "Zonas afectadas por heladas en Bolivia_ 2002"
description: "El mapa temático presenta una categoría con ocho grados de ocurrencia de heladas las cuales están en relación con el numero de días promedio por año en que se presenta este fenómeno atmosférico, en gran parte del Altiplano al ser una zona muy afectada debe prepararse para más heladas, tormentas, in…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_heladas_helfilt"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_heladas_helfilt)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_heladas_helfilt/metadata.json"
    title: "Metadatos de geonode:heladas_helfilt en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_heladas_helfilt/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Zonas afectadas por heladas en Bolivia_ 2002"
    alt_label:
      - "geonode:heladas_helfilt"
      - "geodatosbolivia_presidencia_geobolivia_geonode_heladas_helfilt"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_heladas_helfilt/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 386037
      sha256: "cbb77089144238dd5dc0034c3593e77bc90affe674d8266f5f831672119cbc8e"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_heladas_helfilt/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1381674
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_heladas_helfilt/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 185379
      sha256: "4e50ab497df471f16f56f9b8e18dd7c12e4387d2512f989e4f0dc385657d2748"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_heladas_helfilt/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_heladas_helfilt/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_heladas_helfilt/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.650306, -22.890974, -64.224852, -13.896989]
---

# Zonas afectadas por heladas en Bolivia_ 2002

El mapa temático presenta una categoría con ocho grados de ocurrencia de heladas las cuales están en relación con el numero de días promedio por año en que se presenta este fenómeno atmosférico, en gran parte del Altiplano al ser una zona muy afectada debe prepararse para más heladas, tormentas, inundaciones y granizos, perjudicando así a la producción agrícola, pecuaria, crecerán las necesidades de agua para riego y la competencia para el acceso al líquido elemental, problemas con la generación de energía. Se prevé un problema de desertización en áreas altiplánicas y de las cordilleras occidental y oriental”. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo, en el año 2002 a escala 1: 1000000.

## Ficha técnica

- **Capa original:** `geonode:heladas_helfilt`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_heladas_helfilt`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_heladas_helfilt)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 887
- **Extensión WGS84:** `[-69.650306, -22.890974, -64.224852, -13.896989]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_heladas_helfilt/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_heladas_helfilt) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_heladas_helfilt`).
[^metadata]: Metadatos de geonode:heladas_helfilt en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_heladas_helfilt/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_heladas_helfilt/datapackage.json`).
