---
type: "Dataset"
title: "Mapa de amenaza de heladas de la macroregión del Chaco Boliviano, 2006"
description: "El mapa muestra el el grado de amenaza a heladas en la región chaqueña, entendiendo por helada aquellas temperaturas a 0 grados o por debajo de esa temperatura,induciendo la probabilidad de ocurrencia de este fenómeno en base a una relación entre helada y altura, generando 5 clases de amenaza: muy…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_heladas"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_heladas)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_heladas/metadata.json"
    title: "Metadatos de geonode:gran_chaco_heladas en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_heladas/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de amenaza de heladas de la macroregión del Chaco Boliviano, 2006"
    alt_label:
      - "geonode:gran_chaco_heladas"
      - "geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_heladas"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_heladas/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1704359
      sha256: "ce96666b6c7a81622308d47d234e4e190c2de7196fd6113d58406247043b4b92"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_heladas/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4916773
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_heladas/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 416523
      sha256: "bea325ca2d729e72fbb5e3fbb2d0414cc89ea6eafb19cbb61720606037bec69f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_heladas/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_heladas/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_heladas/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.440655, -22.338129, -58.775032, -18.008258]
---

# Mapa de amenaza de heladas de la macroregión del Chaco Boliviano, 2006

El mapa muestra el el grado de amenaza a heladas en la región chaqueña, entendiendo por helada aquellas temperaturas a 0 grados o por debajo de esa temperatura,induciendo la probabilidad de ocurrencia de este fenómeno en base a una relación entre helada y altura, generando 5 clases de amenaza: muy alta, alta, media, baja y muy baja.\\nElaborado por el proyecto "Plan de ordenamiento territorial del chaco boliviano" (PLANCHACO) en el año 2006, producto del esfuerzo del Estado Boliviano, a través del Ministerio de Planificación del Desarrollo, mediante el Viceministerio de Planificación Territorial y Medio Ambiente en coordinación con la Mancomunidad de Municipios del Chaco Boliviano (MANCHABOL) con el apoyo financiero del PNUD.

## Ficha técnica

- **Capa original:** `geonode:gran_chaco_heladas`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_heladas`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_heladas)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 4508
- **Extensión WGS84:** `[-64.440655, -22.338129, -58.775032, -18.008258]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_heladas/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_heladas) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_gran_chaco_heladas`).
[^metadata]: Metadatos de geonode:gran_chaco_heladas en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_heladas/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_gran_chaco_heladas/datapackage.json`).
