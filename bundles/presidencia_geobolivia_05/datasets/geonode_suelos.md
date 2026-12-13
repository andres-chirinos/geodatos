---
type: "Dataset"
title: "Mapa digital de suelos de Bolivia - FAO/UNESCO"
description: "Extracto del mapa de suelos del mundo correspondiente a Bolivia, elaborado por la FAO-UNESCO y publicado entre 1974 y 1978 a escala 1:5 000000. En este trabajo, la FAO ha recogido información de perfiles de suelo de proyectos ejecutados anteriormente por este organismo. La información de perfiles d…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_suelos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_suelos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_suelos/metadata.json"
    title: "Metadatos de geonode:suelos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_suelos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa digital de suelos de Bolivia - FAO/UNESCO"
    alt_label:
      - "geonode:suelos"
      - "geodatosbolivia_presidencia_geobolivia_geonode_suelos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_suelos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 282723
      sha256: "226b7b533b3d53142dbd5762ba85dd7c162e03973ca4da28f03a4faeb30671bd"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_suelos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1244990
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_suelos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 241847
      sha256: "9a79ef7ba22d43028e37a68c2ff91153895396608005eee17a5abca0273a1ed5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_suelos/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_suelos/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_suelos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.034304, -22.903343, -57.453504, -9.666244]
---

# Mapa digital de suelos de Bolivia - FAO/UNESCO

Extracto del mapa de suelos del mundo correspondiente a Bolivia, elaborado por la FAO-UNESCO y publicado entre 1974 y 1978 a escala 1:5 000000. En este trabajo, la FAO ha recogido información de perfiles de suelo de proyectos ejecutados anteriormente por este organismo. La información de perfiles de suelos contenida en los volúmenes que acompañan este mapa de suelos del mundo (FAO-UNESCO, 1971-81), fue publicada en la taxonomía del suelo (encuesta sobre suelo Staff, 1972) que fue lanzada por el ISRIC. Para este trabajo, un total de 1700 perfiles de suelos fueron analizados y agrupados por la unidad de suelos y el grupo textural de la FAO. Lastimosamente, no todas las combinaciones de textura de la Unidad Tierra-Vegetal del suelo pudieron ser documentadas. Sin embargo, se solicito consejo a los expertos: Dr. F.Nachtergaele y el Dr. E. De Pauw (consultor de clasificación de suelo) para terminar los campos en los cuales no hubieron datos disponibles.

## Ficha técnica

- **Capa original:** `geonode:suelos`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_suelos`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_suelos)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 222
- **Extensión WGS84:** `[-70.034304, -22.903343, -57.453504, -9.666244]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_suelos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_suelos) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_suelos`).
[^metadata]: Metadatos de geonode:suelos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_suelos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_suelos/datapackage.json`).
