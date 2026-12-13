---
type: "Dataset"
title: "vwEncuestasItemGeom"
description: "Capa vectorial estadisticasMunicipales:vwEncuestasItemGeom de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_estadisticasmunicipales_vwencuestasitemgeom"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_estadisticasmunicipales_vwencuestasitemgeom)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/estadisticasmunicipales_vwencuestasitemgeom/metadata.json"
    title: "Metadatos de estadisticasMunicipales:vwEncuestasItemGeom en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/estadisticasmunicipales_vwencuestasitemgeom/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "vwEncuestasItemGeom"
    alt_label:
      - "estadisticasMunicipales:vwEncuestasItemGeom"
      - "geodatosbolivia_lapaz_sit_alt_estadisticasmunicipales_vwencuestasitemgeom"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_estadisticasmunicipales_vwencuestasitemgeom/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 68605
      sha256: "1bd5fc57518b55895bedf18d22a81e1a3f21aefd79783d4dc5548b4c3ba58470"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_estadisticasmunicipales_vwencuestasitemgeom/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 698870
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_estadisticasmunicipales_vwencuestasitemgeom/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 42558
      sha256: "f445a0799eb5cca76a3ed59da549c38db6b754dec8ac8234c12baeac87b21bd4"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/estadisticasmunicipales_vwencuestasitemgeom/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/estadisticasmunicipales_vwencuestasitemgeom/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/estadisticasmunicipales_vwencuestasitemgeom/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.186419, -16.547226, -68.06985, -16.488366]
---

# vwEncuestasItemGeom

Capa vectorial estadisticasMunicipales:vwEncuestasItemGeom de Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `estadisticasMunicipales:vwEncuestasItemGeom`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_estadisticasmunicipales_vwencuestasitemgeom`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_estadisticasmunicipales_vwencuestasitemgeom)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 1738
- **Extensión WGS84:** `[-68.186419, -16.547226, -68.06985, -16.488366]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/estadisticasmunicipales_vwencuestasitemgeom/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_estadisticasmunicipales_vwencuestasitemgeom) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_estadisticasmunicipales_vwencuestasitemgeom`).
[^metadata]: Metadatos de estadisticasMunicipales:vwEncuestasItemGeom en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/estadisticasmunicipales_vwencuestasitemgeom/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/estadisticasmunicipales_vwencuestasitemgeom/datapackage.json`).
