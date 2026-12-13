---
type: "Dataset"
title: "Cuenca Alta del Área Protegida Municipal \"Las Arenas - El Escondido\""
description: "Información geográfica de la Cuenca Alta del Área Protegida Municipal \"Las Arenas - Escondido\", con base legal en la Ordenanza Municipal Nº 007/2010-2011 de 20 de julio de 2010, categorizada como Área Natural de Manejo Integrado (ANMI). Por su ubicación y posición geográfica se encuentran en el mun…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_arroyosmicrocuenca"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_arroyosmicrocuenca)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_arroyosmicrocuenca/metadata.json"
    title: "Metadatos de geonode:mmaya_arroyosmicrocuenca en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_arroyosmicrocuenca/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cuenca Alta del Área Protegida Municipal \"Las Arenas - El Escondido\""
    alt_label:
      - "geonode:mmaya_arroyosmicrocuenca"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_arroyosmicrocuenca"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_arroyosmicrocuenca/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 43727
      sha256: "b939f8f3eb6ae1a138d9c2f257d970f44fff3f46e2ff4885e903dec16563493f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_arroyosmicrocuenca/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 139800
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_arroyosmicrocuenca/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 31871
      sha256: "5be067792a63af869fbee851f308c191b3286c51af3c7ca7e1d7146a2057de2d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_arroyosmicrocuenca/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_arroyosmicrocuenca/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_arroyosmicrocuenca/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.414673, -10.932079, -65.357445, -10.803918]
---

# Cuenca Alta del Área Protegida Municipal "Las Arenas - El Escondido"

Información geográfica de la Cuenca Alta del Área Protegida Municipal "Las Arenas - Escondido", con base legal en la Ordenanza Municipal Nº 007/2010-2011 de 20 de julio de 2010, categorizada como Área Natural de Manejo Integrado (ANMI). Por su ubicación y posición geográfica se encuentran en el municipio de Guayaramerín del departamento de Beni; es una de las microcuencas de vital importancia para el municipio ya que de acuerdo a los antecedentes es un gran centro de agrobiodiversidad y fuente de agua principal para la población.

## Ficha técnica

- **Capa original:** `geonode:mmaya_arroyosmicrocuenca`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_arroyosmicrocuenca`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_arroyosmicrocuenca)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-65.414673, -10.932079, -65.357445, -10.803918]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_arroyosmicrocuenca/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_arroyosmicrocuenca) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_arroyosmicrocuenca`).
[^metadata]: Metadatos de geonode:mmaya_arroyosmicrocuenca en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_arroyosmicrocuenca/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_arroyosmicrocuenca/datapackage.json`).
