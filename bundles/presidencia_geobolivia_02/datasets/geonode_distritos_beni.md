---
type: "Dataset"
title: "Distritos Municipio de Trinidad Departamento Beni, Bolivia 2018"
description: "El mapa muestra los 12 distritos del municipio de Trinidad, departamento del Beni. información obtenida del geoportal del Viceministerio de Electricidad y Energías Alternativas, dato de la Empresa Nacional de Electrificación (ENDE) del Beni, actualizado a noviembre del 2018."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_distritos_beni"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_distritos_beni)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distritos_beni/metadata.json"
    title: "Metadatos de geonode:distritos_beni en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distritos_beni/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Distritos Municipio de Trinidad Departamento Beni, Bolivia 2018"
    alt_label:
      - "geonode:distritos_beni"
      - "geodatosbolivia_presidencia_geobolivia_geonode_distritos_beni"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_distritos_beni/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10004
      sha256: "0337a81bc9284a6f9eb9b8dcbd96c27cd5e28f0f6912b1e913b95f668fd4f588"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_distritos_beni/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 18821
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_distritos_beni/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 25627
      sha256: "6a4f18c09a088e14a7fb99c1ad64c3355813babb5ad596206cd6d9846a428b9f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distritos_beni/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distritos_beni/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distritos_beni/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.012594, -14.962654, -64.389655, -14.747795]
---

# Distritos Municipio de Trinidad Departamento Beni, Bolivia 2018

El mapa muestra los 12 distritos del municipio de Trinidad, departamento del Beni. información obtenida del geoportal del Viceministerio de Electricidad y Energías Alternativas, dato de la Empresa Nacional de Electrificación (ENDE) del Beni, actualizado a noviembre del 2018.

## Ficha técnica

- **Capa original:** `geonode:distritos_beni`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_distritos_beni`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_distritos_beni)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 12
- **Extensión WGS84:** `[-65.012594, -14.962654, -64.389655, -14.747795]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distritos_beni/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_distritos_beni) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_distritos_beni`).
[^metadata]: Metadatos de geonode:distritos_beni en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distritos_beni/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_distritos_beni/datapackage.json`).
