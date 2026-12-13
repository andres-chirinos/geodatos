---
type: "Dataset"
title: "Mapa de rios principales de Bolivia - IGM escala 250000"
description: "Este mapa presenta la distribución y características de los principales afluentes del territorio nacional. Elaborado y digitalizado en el año 2003, en la sección de cartografía del Instituto Geográfico Militar – IGM Bolivia, en base a mapas de presición de la carta nacional a escala 250000."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_rios_poly_250000"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_rios_poly_250000)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_poly_250000/metadata.json"
    title: "Metadatos de geonode:rios_poly_250000 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_poly_250000/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de rios principales de Bolivia - IGM escala 250000"
    alt_label:
      - "geonode:rios_poly_250000"
      - "geodatosbolivia_presidencia_geobolivia_geonode_rios_poly_250000"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_rios_poly_250000/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 29642036
      sha256: "bfc417477b1610490fa29086125bcbf0336b9d1788d184a2df90ef69e0e32d7b"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_rios_poly_250000/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 79511898
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_rios_poly_250000/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1557595
      sha256: "16ae375610d84814508b63ca9e31852e2f1941048cad700a5717254035efade5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_poly_250000/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_poly_250000/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_poly_250000/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.583592, -22.878003, -57.452173, -9.652698]
---

# Mapa de rios principales de Bolivia - IGM escala 250000

Este mapa presenta la distribución y características de los principales afluentes del territorio nacional.  Elaborado y digitalizado en el  año 2003, en la sección de cartografía del Instituto Geográfico Militar – IGM Bolivia,  en base a mapas de presición de la carta nacional a escala 250000.

## Ficha técnica

- **Capa original:** `geonode:rios_poly_250000`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_rios_poly_250000`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_rios_poly_250000)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:900913`
- **Número de entidades:** 784
- **Extensión WGS84:** `[-69.583592, -22.878003, -57.452173, -9.652698]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_poly_250000/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_rios_poly_250000) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_rios_poly_250000`).
[^metadata]: Metadatos de geonode:rios_poly_250000 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_poly_250000/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_rios_poly_250000/datapackage.json`).
