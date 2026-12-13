---
type: "Dataset"
title: "Mapa de Amenza por Helada - Municipio Calacoto"
description: "El mapa presenta el grado de amenaza por heladas del Municipio de Calacoto, originadas por el enfriamiento de la capa de aire próxima al suelo. Definida en base a la temperatura, extensión geográfica, intensidad, probabilidad de ocurrencia, frecuencia y duración del fenómeno. En base a las cuales s…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "geobolivia_2021"
  - "geojson"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geobolivia_prrd.amenza_helada_calacoto"
    title: "Ítem archivado en Archive.org (geobolivia_prrd.amenza_helada_calacoto)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv"
    title: "Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv)"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2021-04-28T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Amenza por Helada - Municipio Calacoto"
    alt_label:
      - "prrd:amenza_helada_calacoto"
      - "geobolivia_prrd.amenza_helada_calacoto"
  distributions:
    - ref: "https://archive.org/download/geobolivia_prrd.amenza_helada_calacoto/prrd:amenza_helada_calacoto.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 56441
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/geobolivia_2021.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
---

# Mapa de Amenza por Helada - Municipio Calacoto

El mapa presenta el grado de amenaza por heladas del Municipio de Calacoto, originadas por el enfriamiento de la capa de aire próxima al suelo. Definida en base a la temperatura, extensión geográfica, intensidad, probabilidad de ocurrencia, frecuencia y duración del fenómeno. En base a las cuales se identifican cuatro categorías: Muy alta, Alta, Media y Baja. Elaborado por el programa de Promoción de la Sustentabilidad y Conocimientos Compartidos - PROSUCO con intervención del Programa de Reducción de Riesgos y Desastres PRRD III componente 2, en el año 2012.

## Ficha técnica

- **Capa original:** `prrd:amenza_helada_calacoto`[^metadata]
- **Fuente:** [GeoBolivia — Archivo histórico 2021](../services/geobolivia_2021.md)
- **Ítem Archive.org:** [`geobolivia_prrd.amenza_helada_calacoto`](https://archive.org/details/geobolivia_prrd.amenza_helada_calacoto)[^archive]
- **Fecha de archivado:** `2021-04-28`

[^archive]: Ítem archivado en Archive.org (geobolivia_prrd.amenza_helada_calacoto) (`https://archive.org/details/geobolivia_prrd.amenza_helada_calacoto`).
[^metadata]: Catálogo histórico GeoBolivia 2021 (archivar/geobolivia_2021/catalogo.csv) (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/geobolivia_2021/catalogo.csv`).
