---
type: "Dataset"
title: "Localización de Postes Departamento del Beni, Bolivia 2018"
description: "El mapa muestra la localización de postes que corresponde para la electrificación en el departamento del Beni, información obtenida del geoportal del Viceministerio de Electricidad y Energías Alternativas, dato de la Empresa Nacional de Electrificación (ENDE) del Beni, actualizado a septiembre del…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_postes_beni"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_postes_beni)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_postes_beni/metadata.json"
    title: "Metadatos de geonode:postes_beni en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_postes_beni/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de Postes Departamento del Beni, Bolivia 2018"
    alt_label:
      - "geonode:postes_beni"
      - "geodatosbolivia_presidencia_geobolivia_geonode_postes_beni"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_postes_beni/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2994024
      sha256: "89a730ce813614222b2440e39109c95002eb847514fa27d227469b57d85c60ee"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_postes_beni/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 15614657
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_postes_beni/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 341352
      sha256: "0277e07dc91479559eff464927bebdfb769eed9162545446bc612bfde9932821"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_postes_beni/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_postes_beni/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_postes_beni/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.533241, -15.692147, -61.871652, -12.289719]
---

# Localización de Postes Departamento del Beni, Bolivia 2018

El mapa muestra la localización de postes que corresponde para la electrificación en el departamento del Beni, información obtenida del geoportal del Viceministerio de Electricidad y Energías Alternativas, dato de la Empresa Nacional de Electrificación (ENDE) del Beni, actualizado a septiembre del 2018.

## Ficha técnica

- **Capa original:** `geonode:postes_beni`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_postes_beni`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_postes_beni)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 44913
- **Extensión WGS84:** `[-67.533241, -15.692147, -61.871652, -12.289719]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_postes_beni/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_postes_beni) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_postes_beni`).
[^metadata]: Metadatos de geonode:postes_beni en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_postes_beni/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_postes_beni/datapackage.json`).
