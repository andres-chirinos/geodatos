---
type: "Dataset"
title: "Mapa de poliductos en Bolivia_ 2002"
description: "Este mapa muestra las redes de tuberías destinados al transporte de hidrocarburos o productos terminados en todo el país, su localización se encuentra predominantemente en la llanura Chaco-Beniana, Cordillera Oriental y el Altiplano, donde la actividad y presencia antrópica es alta, y los grados de…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_poliductos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_poliductos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_poliductos/metadata.json"
    title: "Metadatos de geonode:poliductos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_poliductos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de poliductos en Bolivia_ 2002"
    alt_label:
      - "geonode:poliductos"
      - "geodatosbolivia_presidencia_geobolivia_geonode_poliductos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_poliductos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9940
      sha256: "6b86f56dbbead442fa5223627124047e0992f19bfba9a8ced5c3ecae3828dd6c"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_poliductos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 16035
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_poliductos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24029
      sha256: "739e2dedce6cd5954dc7621fef32decc711fd04e2dceb0bacb314a95a3a8a645"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_poliductos/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_poliductos/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_poliductos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.212125, -21.561226, -62.924851, -16.577161]
---

# Mapa de poliductos en Bolivia_ 2002

Este mapa muestra las redes de tuberías destinados al transporte de hidrocarburos o productos terminados en todo el país, su localización se encuentra predominantemente en la llanura Chaco-Beniana, Cordillera Oriental y el Altiplano, donde la actividad y presencia antrópica es alta, y los grados de vulnerabilidad variaran de acuerdo al grado de desarrollo alcanzado por las poblaciones. Elaborado por la Unidad de Ordenamiento Territorial del Ministerio de Planificación del Desarrollo, en el año 2002 a escala 1: 1000000.

## Ficha técnica

- **Capa original:** `geonode:poliductos`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_poliductos`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_poliductos)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 18
- **Extensión WGS84:** `[-68.212125, -21.561226, -62.924851, -16.577161]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_poliductos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_poliductos) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_poliductos`).
[^metadata]: Metadatos de geonode:poliductos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_poliductos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_poliductos/datapackage.json`).
